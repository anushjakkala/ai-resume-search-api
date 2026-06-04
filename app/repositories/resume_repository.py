from app.core.database import mongodb

from app.models.search_response import (
    SearchResponse
)


class ResumeRepository:

    def search(
        self,
        mongo_query: dict,
        page_number: int = 0,
        page_size: int = 10,
        sort_by: str | None = None,
        sort_order: str = "desc"
    ):

        total_count = (
            mongodb
            .resumes_collection
            .count_documents(
                mongo_query
            )
        )

        cursor = (
            mongodb
            .resumes_collection
            .find(mongo_query)
        )

        if sort_by:

            cursor = cursor.sort(
                sort_by,
                -1 if sort_order == "desc" else 1
            )

        cursor = (
            cursor
            .skip(page_number * page_size)
            .limit(page_size)
        )

        resumes = []

        for document in cursor:

            document["_id"] = str(
                document["_id"]
            )

            resumes.append(
                document
            )

        return SearchResponse(
            pageNumber=page_number,
            pageSize=page_size,
            totalCount=total_count,
            resumes=resumes
        )


resume_repository = ResumeRepository()