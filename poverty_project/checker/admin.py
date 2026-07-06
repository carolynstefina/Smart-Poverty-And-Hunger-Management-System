"""
admin.py  –  MongoDB connection and database CRUD helpers.
"""
import os
from pymongo import MongoClient
from bson.objectid import ObjectId

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")

try:
    _client  = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    _client.server_info()
    _db      = _client["welfare_db"]
    families = _db["families"]
    print("✅  MongoDB connected successfully!")
except Exception as _e:
    print(f"⚠️  MongoDB connection failed: {_e}")
    families = None


def insert_family(record: dict):
    """Insert a record. Returns inserted ObjectId as string, or None."""
    if families is None:
        return None
    return str(families.insert_one(record).inserted_id)


def get_all_families(query: dict = None):
    """Return list of family docs matching query (newest first)."""
    if families is None:
        return []
    docs = list(families.find(query or {}).sort("_id", -1))
    for doc in docs:
        doc["_id"] = str(doc["_id"])
    return docs


def delete_family(record_id: str):
    """Delete one document by string ObjectId."""
    if families is None:
        return
    families.delete_one({"_id": ObjectId(record_id)})


def count_families(query: dict = None):
    """Return document count for query."""
    if families is None:
        return 0
    return families.count_documents(query or {})
