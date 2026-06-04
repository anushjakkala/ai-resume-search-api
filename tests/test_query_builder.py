# tests/test_query_builder.py

from app.builders.mongo_query_builder import (
    MongoQueryBuilder
)

from app.models.search_intent import (
    SearchIntent,
    ExpandedTerm
)


def test_skill_query():

    intent = SearchIntent(
        skills=[
            ExpandedTerm(
                originalTerm="Hadoop",
                expandedTerms=["Hadoop"]
            )
        ]
    )

    query = (
        MongoQueryBuilder.build(
            intent
        )
    )

    assert "$and" in query