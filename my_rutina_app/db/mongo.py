import asyncio
import os
from pymongo import AsyncMongoClient
from pymongo.asynchronous.collection import AsyncCollection
from pymongo.server_api import ServerApi


_client: AsyncMongoClient | None = None
_users_collection: AsyncCollection | None = None
_collection_lock: asyncio.Lock | None = None


async def get_users_collection() -> AsyncCollection:
    global _client, _users_collection, _collection_lock

    if _users_collection is not None:
        return _users_collection

    if _collection_lock is None:
        _collection_lock = asyncio.Lock()

    async with _collection_lock:
        if _users_collection is not None:
            return _users_collection

        uri = os.getenv("MONGO_URI")
        db_name = os.getenv("MONGO_DB", "rutinas_db")
        if not uri:
            raise RuntimeError("Falta configurar la variable de entorno MONGO_URI.")

        _client = AsyncMongoClient(uri, server_api=ServerApi("1"), serverSelectionTimeoutMS=5000)
        db = _client[db_name]
        users = db["usuarios"]
        await users.create_index("usuario", unique=True)
        _users_collection = users

    return _users_collection

async def cargar_usuarios_db() -> dict[str, str]:
    users = await get_users_collection()
    usuarios: dict[str, str] = {}
    async for doc in users.find({}, {"usuario": 1, "password": 1, "_id": 0}):
        if "usuario" in doc and "password" in doc:
            usuarios[doc["usuario"]] = doc["password"]
    return usuarios


async def guardar_usuario_db(usuario: str, hash_clave: str):
    users = await get_users_collection()
    resultado = await users.insert_one({
        "usuario": usuario,
        "password": hash_clave,
        "rutinas": [],
    })
    return resultado.inserted_id


async def cargar_rutinas_db(usuario: str) -> list[dict]:
    users = await get_users_collection()
    usr_encontrado = await users.find_one({"usuario": usuario}, {"rutinas": 1, "_id": 0})
    if usr_encontrado:
        return usr_encontrado.get("rutinas", [])
    return []


async def guardar_rutinas_db(usuario: str, lista_rutinas: list[dict]):
    users = await get_users_collection()
    await users.update_one({"usuario": usuario}, {"$set": {"rutinas": lista_rutinas}})


async def cargar_ejercicios_db(usuario: str) -> list[dict]:
    users = await get_users_collection()
    doc = await users.find_one({"usuario": usuario}, {"ejercicios": 1, "_id": 0})
    if doc:
        return doc.get("ejercicios", [])
    return []


async def guardar_ejercicios_db(usuario: str, lista_ejercicios: list[dict]):
    users = await get_users_collection()
    await users.update_one(
        {"usuario": usuario},
        {"$set": {"ejercicios": lista_ejercicios}},
        upsert=True,
    )


async def cargar_asistencias_db(usuario: str) -> list[str]:
    users = await get_users_collection()
    doc = await users.find_one({"usuario": usuario}, {"asistencias": 1, "_id": 0})
    if doc:
        return doc.get("asistencias", [])
    return []


async def guardar_asistencias_db(usuario: str, asistencias: list[str]):
    users = await get_users_collection()
    await users.update_one(
        {"usuario": usuario},
        {"$set": {"asistencias": asistencias}},
        upsert=True,
    )



# <---- Posible elminiacion porque cambie las notas ----> 
async def guardar_notas_rutina_db(usuario: str, id_rutina: str, notas: list[dict]):
    users = await get_users_collection()
    campo_update = f"notas.{id_rutina}"
    await users.update_one(
        {"usuario": usuario},
        {"$set": {campo_update: notas}},
        upsert=True,
    )


async def cargar_notas_rutina_db(usuario: str, rutina_id: str) -> list[dict]:
    users = await get_users_collection()
    doc = await users.find_one(
        {"usuario": usuario},
        {f"notas.{rutina_id}": 1, "_id": 0},
    )
    if doc and "notas" in doc and rutina_id in doc["notas"]:
        return doc["notas"][rutina_id]
    return []
# <------------------- ############# ------------------>