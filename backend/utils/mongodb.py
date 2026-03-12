import os
import uuid
from datetime import datetime, timezone

from pymongo import MongoClient, DESCENDING
from dotenv import load_dotenv

load_dotenv()


class MongoDBClient:
    _instance = None
    _client = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._client = MongoClient(
                os.getenv("MONGODB_URI", "mongodb://localhost:27017"),
                serverSelectionTimeoutMS=5000,
            )
        return cls._instance

    @property
    def client(self):
        return self._client

    @property
    def db(self):
        return self._client[os.getenv("MONGODB_NAME", "ai_search_strategy")]

    @property
    def queries_collection(self):
        return self.db["search_queries"]

    def save_query(self, data):
        """Query result save karo. Returns query_id."""
        query_id = str(uuid.uuid4())[:8]
        document = {
            "query_id": query_id,
            "problem_description": data.get("problem_description", ""),
            "domain": data.get("domain", "patent"),
            "generated_at": datetime.now(timezone.utc),
            "concepts": data.get("concepts", []),
            "synonyms": data.get("synonyms", []),
            "clusters": data.get("clusters", []),
            "boolean_query": data.get("boolean_query", ""),
            "strategies": data.get("strategies", []),
            "exclusions": data.get("exclusions", []),
            "explanations": data.get("explanations", {}),
        }
        self.queries_collection.insert_one(document)
        return query_id

    def get_query(self, query_id):
        return self.queries_collection.find_one(
            {"query_id": query_id}, {"_id": 0}
        )

    def list_queries(self, limit=50):
        cursor = self.queries_collection.find(
            {},
            {"_id": 0, "query_id": 1, "problem_description": 1,
             "domain": 1, "generated_at": 1, "boolean_query": 1}
        ).sort("generated_at", DESCENDING).limit(limit)
        return list(cursor)

    def delete_query(self, query_id):
        result = self.queries_collection.delete_one({"query_id": query_id})
        return result.deleted_count > 0