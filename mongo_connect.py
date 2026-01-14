#!/usr/bin/env python3
"""
Simple MongoDB connection example using pymongo.
Usage:
  - Set environment variable `MONGO_URI` to your MongoDB connection string (e.g. mongodb://user:pass@host:port)
  - Optionally set `MONGO_DB` and `MONGO_COLLECTION`.
  - Run: `python mongo_connect.py`
"""
from __future__ import annotations

import os
import sys
from typing import Optional

from pymongo import MongoClient


def get_client(uri: Optional[str] = None) -> MongoClient:
    uri = uri or os.getenv("MONGO_URI")
    if not uri:
        print("Environment variable MONGO_URI is not set. Set it to your MongoDB connection string.")
        sys.exit(1)
    return MongoClient(uri)


def get_db(client: MongoClient, db_name: Optional[str] = None):
    db_name = db_name or os.getenv("MONGO_DB", "test")
    return client[db_name]


def sample_insert_and_find(collection, document: dict):
    result = collection.insert_one(document)
    print("Inserted document id:", result.inserted_id)
    found = collection.find_one({"_id": result.inserted_id})
    print("Found document:", found)


def main():
    client = get_client()
    db = get_db(client)
    coll_name = os.getenv("MONGO_COLLECTION", "demo_collection")
    collection = db[coll_name]

    print("Connected to MongoDB. DB:", db.name, "Collection:", collection.name)

    demo_doc = {"name": "example", "value": 42}
    sample_insert_and_find(collection, demo_doc)


if __name__ == "__main__":
    main()
