import os
from motor.motor_asyncio import AsyncIOMotorClient

client = AsyncIOMotorClient(os.getenv("MONGODB_URI"))
db = client[os.getenv("MONGODB_DB")]
collection = db[os.getenv("MONGODB_COLLECTION")]


async def insert_candidate(doc):
    await collection.insert_one(doc)


async def get_candidate_by_candidate_id(cid):
    return await collection.find_one({"candidate_id": cid})


async def list_candidates_summary():
    cursor = collection.find({}, {"candidate_id": 1, "skills": 1})
    return [doc async for doc in cursor]
