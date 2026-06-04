# tests/test_validator_service.py

from app.services.expansion_validator_service import (
    expansion_validator_service
)


def test_job_title_validation():

    result = (
        expansion_validator_service.validate(
            "jobTitles",
            [
                "Data Engineer",
                "Random Title"
            ]
        )
    )

    assert "Data Engineer" in result
    assert "Random Title" not in result