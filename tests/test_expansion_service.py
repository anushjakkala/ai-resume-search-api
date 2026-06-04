# tests/test_expansion_service.py

from app.services.expansion_service import (
    expansion_service
)


def test_hadoop_expansion():

    result = expansion_service.expand(
        "skills",
        "Hadoop",
        []
    )

    assert "Hadoop" in result