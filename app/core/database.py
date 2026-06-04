from pymongo import MongoClient
from pymongo.errors import PyMongoError

from app.core.config import settings


class MongoDatabase:

    def __init__(self):

        self.client = MongoClient(
            settings.MONGO_URI,
            maxPoolSize=50,
            minPoolSize=5
        )

        self.database = self.client[
            settings.DATABASE_NAME
        ]

    @property
    def resumes_collection(self):

        return self.database[
            settings.COLLECTION_NAME
        ]

    def health_check(
        self
    ) -> bool:

        try:

            self.client.admin.command(
                "ping"
            )

            return True

        except PyMongoError:

            return False


mongodb = MongoDatabase()