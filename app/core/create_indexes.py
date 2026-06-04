from pymongo import MongoClient

from app.core.config import settings
from app.core.logger import logger
from app.core.index_definitions import (
    INDEX_DEFINITIONS
)


def create_indexes():

    client = MongoClient(
        settings.MONGO_URI
    )

    database = client[
        settings.DATABASE_NAME
    ]

    collection = database[
        settings.COLLECTION_NAME
    ]

    try:

        for index in INDEX_DEFINITIONS:

            collection.create_index(
                index["fields"],
                name=index["name"]
            )

        logger.info(
            "Mongo indexes created successfully"
        )

    except Exception as exc:

        logger.exception(
            f"Failed to create indexes: {exc}"
        )

        raise


if __name__ == "__main__":

    create_indexes()