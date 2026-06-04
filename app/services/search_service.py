from app.services.llm_parser_service import (
    llm_parser_service
)

from app.builders.mongo_query_builder import (
    MongoQueryBuilder
)

from app.repositories.resume_repository import (
    resume_repository
)

from app.services.ranking_service import (
    ranking_service
)

from app.utils.serializer import (
    serialize_resume
)

from app.core.logger import (
    logger
)


class SearchService:

    def search(
        self,
        query: str,
        page_number: int = 0,
        page_size: int = 10,
        sort_by: str | None = None,
        sort_order: str = "desc",
        debug: bool = False
    ):

        logger.info(
            f"Incoming Query: {query}"
        )

        intent = (
            llm_parser_service.parse(
                query
            )
        )

        logger.info(
            f"Parsed Intent: {intent.model_dump()}"
        )

        mongo_query = (
            MongoQueryBuilder.build(
                intent
            )
        )

        logger.info(
            f"Mongo Query: {mongo_query}"
        )

        search_result = (
            resume_repository.search(
                mongo_query,
                page_number,
                page_size,
                sort_by,
                sort_order
            )
        )

        ranked_results = (
            ranking_service.rank(
                search_result.resumes,
                intent
            )
        )

        search_result.resumes = [
            {
                "score": item["score"],
                **serialize_resume(
                    item["resume"]
                )
            }
            for item in ranked_results
        ]

        logger.info(
            f"Results Found: {search_result.totalCount}"
        )

        response = {
            "data": search_result.model_dump()
        }

        if debug:

            mongo_fields_searched = []

            for (
                field_name,
                search_fields
            ) in MongoQueryBuilder.FIELD_MAPPING.items():

                values = getattr(
                    intent,
                    field_name
                )

                if values:

                    mongo_fields_searched.extend(
                        search_fields
                    )

            response["debug"] = {
                "parsedIntent": intent.model_dump(),
                "mongoFieldsSearched": list(
                    dict.fromkeys(
                        mongo_fields_searched
                    )
                ),
                "mongoQuery": mongo_query
            }

        return response
    

search_service = SearchService()