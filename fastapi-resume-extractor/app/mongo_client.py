import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("MONGODB_DB")
COLLECTION_NAME = os.getenv("MONGODB_COLLECTION")

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


async def insert_candidate(doc: dict):
    await collection.insert_one(doc)


async def get_candidate_by_candidate_id(cid: str):
    return await collection.find_one({"candidate_id": cid})


async def list_candidates_summary():
    cursor = collection.find({}, {"candidate_id": 1, "skills": 1})
    return [doc async for doc in cursor]
