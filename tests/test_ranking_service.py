# tests/test_ranking_service.py

from app.services.ranking_service import (
    ranking_service
)


def test_rank_returns_list():

    result = ranking_service.rank(
        [],
        None
    )

    assert isinstance(
        result,
        list
    )