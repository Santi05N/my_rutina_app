import bcrypt
import reflex as rx
from pymongo.errors import DuplicateKeyError
from ..db.mongo import get_users_collection, cargar_usuarios_db, guardar_usuario_db


class AuthState(rx.State):
    vista_auth: str = "login"  # "login" o "registro"
    autenticado: bool = False
    usuario_actual: str = ""

    usuario: str = ""
    password: str = ""
    confirm_password: str = ""

    mensaje_error: str = ""
    mensaje_exito: str = ""
    cargando: bool = False

    def _limpiar_campos(self):
        self.password = ""
        self.confirm_password = ""
        self.mensaje_error = ""
        self.mensaje_exito = ""

    @rx.event
    def ir_a_registro(self):
        self._limpiar_campos()
        self.vista_auth = "registro"

    @rx.event
    def ir_a_login(self):
        self._limpiar_campos()
        self.vista_auth = "login"

    @rx.event
    def set_usuario(self, value: str):
        self.usuario = value
        self.mensaje_error = ""

    @rx.event
    def set_password(self, value: str):
        self.password = value
        self.mensaje_error = ""

    @rx.event
    def set_confirm_password(self, value: str):
        self.confirm_password = value
        self.mensaje_error = ""

    @rx.event
    def login(self):
        self.mensaje_error = ""
        self.mensaje_exito = ""

        nombre_usuario = self.usuario.strip().lower()
        clave = self.password

        if not nombre_usuario or not clave:
            self.mensaje_error = "Ingresa tu usuario y contraseña."
            return

        self.cargando = True
        try:
            usuarios = cargar_usuarios_db()
            hash_guardado = usuarios.get(nombre_usuario)

            if not hash_guardado:
                self.mensaje_error = "Usuario o contraseña incorrectos."
                return

            if isinstance(hash_guardado, str):
                hash_guardado_bytes = hash_guardado.encode("utf-8")
            else:
                hash_guardado_bytes = hash_guardado

            if not bcrypt.checkpw(clave.encode("utf-8"), hash_guardado_bytes):
                self.mensaje_error = "Usuario o contraseña incorrectos."
                return

            self.usuario_actual = nombre_usuario
            self.autenticado = True
            self.password = ""
            self.confirm_password = ""
        except Exception as exc:
            self.mensaje_error = f"Error al iniciar sesión: {exc}"
        finally:
            self.cargando = False

    @rx.event
    def registrar(self):
        self.mensaje_error = ""
        self.mensaje_exito = ""

        nombre_usuario = self.usuario.strip().lower()
        clave = self.password
        confirmacion = self.confirm_password

        if not nombre_usuario or not clave or not confirmacion:
            self.mensaje_error = "Completa todos los campos."
            return

        if len(nombre_usuario) < 3:
            self.mensaje_error = "El usuario debe tener al menos 3 caracteres."
            return

        if len(clave) < 6:
            self.mensaje_error = "La contraseña debe tener al menos 6 caracteres."
            return

        if clave != confirmacion:
            self.mensaje_error = "Las contraseñas no coinciden."
            return

        self.cargando = True
        try:
            usuarios = cargar_usuarios_db()
            if nombre_usuario in usuarios:
                self.mensaje_error = "Ese nombre de usuario ya está registrado."
                return

            hashed = bcrypt.hashpw(clave.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
            guardar_usuario_db(nombre_usuario, hashed)

            self.password = ""
            self.confirm_password = ""
            self.vista_auth = "login"
            self.mensaje_exito = "Cuenta creada correctamente. Ahora inicia sesión."
        except DuplicateKeyError:
            self.mensaje_error = "Ese nombre de usuario ya está registrado."
        except Exception as exc:
            self.mensaje_error = f"Error al registrar usuario: {exc}"
        finally:
            self.cargando = False

    @rx.event
    def cerrar_sesion(self):
        self.autenticado = False
        self.usuario_actual = ""
        self.usuario = ""
        self.password = ""
        self.confirm_password = ""
        self.mensaje_error = ""
        self.mensaje_exito = ""
        self.vista_auth = "login"