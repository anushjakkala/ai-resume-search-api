from app.domain.response.response_fields import (
    RESPONSE_FIELDS
)


def serialize_resume(
    document: dict
) -> dict:

    response = {
        "id": str(
            document["_id"]
        )
    }

    for field in RESPONSE_FIELDS:

        response[field] = (
            document.get(
                field
            )
        )

    return response