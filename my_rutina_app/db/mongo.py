import os
from functools import lru_cache
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.server_api import ServerApi

DEFAULT_MONGO_URI = (
    "mongodb+srv://san23isco_db_user:cTvI4srzHMItTmke@apprutinas.skxadhh.mongodb.net/?appName=AppRutinas"
)

@lru_cache(maxsize=1)
def get_users_collection() -> Collection:
    uri = os.getenv("MONGO_URI", DEFAULT_MONGO_URI)
    db_name = os.getenv("MONGO_DB", "rutinas_db")
    if not uri:
        raise RuntimeError("Falta configurar la variable de entorno MONGODB_URI.")
    client = MongoClient(uri, server_api=ServerApi("1"), serverSelectionTimeoutMS=5000)
    db = client[db_name]
    users = db["usuarios"]
    users.create_index("usuario", unique=True)
    return users

def cargar_usuarios_db() -> dict[str, str]:
    users = get_users_collection()
    usuarios: dict[str, str] = {}
    for doc in users.find({}, {"usuario": 1, "password": 1, "_id": 0}):
        if "usuario" in doc and "password" in doc:
            usuarios[doc["usuario"]] = doc["password"]
    return usuarios


def guardar_usuario_db(usuario: str, hash_clave: str):
    users = get_users_collection()
    resultado = users.insert_one({
        "usuario": usuario,
        "password": hash_clave,
        "rutinas": [],
    })
    return resultado.inserted_id


def cargar_rutinas_db(usuario: str) -> list[dict]:
    users = get_users_collection()
    usr_encontrado = users.find_one({"usuario": usuario}, {"rutinas": 1, "_id": 0})
    if usr_encontrado:
        return usr_encontrado.get("rutinas", [])
    return []


def guardar_rutinas_db(usuario: str, lista_rutinas: list[dict]):
    users = get_users_collection()
    users.update_one({"usuario": usuario}, {"$set": {"rutinas": lista_rutinas}})


def cargar_ejercicios_db(usuario: str) -> list[dict]:
    users = get_users_collection()
    doc = users.find_one({"usuario": usuario}, {"ejercicios": 1, "_id": 0})
    if doc:
        return doc.get("ejercicios", [])
    return []


def guardar_ejercicios_db(usuario: str, lista_ejercicios: list[dict]):
    users = get_users_collection()
    users.update_one(
        {"usuario": usuario},
        {"$set": {"ejercicios": lista_ejercicios}},
        upsert=True,
    )



# <---- Posible elminiacion porque cambie las notas ----> 
def guardar_notas_rutina_db(usuario: str, id_rutina: str, notas: list[dict]):
    users = get_users_collection()
    campo_update = f"notas.{id_rutina}"
    users.update_one(
        {"usuario": usuario},
        {"$set": {campo_update: notas}},
        upsert=True,
    )


def cargar_notas_rutina_db(usuario: str, rutina_id: str) -> list[dict]:
    users = get_users_collection()
    doc = users.find_one(
        {"usuario": usuario},
        {f"notas.{rutina_id}": 1, "_id": 0},
    )
    if doc and "notas" in doc and rutina_id in doc["notas"]:
        return doc["notas"][rutina_id]
    return []
# <------------------- ############# ------------------>