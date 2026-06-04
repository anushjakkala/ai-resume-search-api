from pydantic import BaseModel, Field


class SearchRequest(BaseModel):

    orgId: str = Field(...)

    query: str = Field(
        ...,
        min_length=1
    )

    pageNumber: int = Field(
        default=0,
        ge=0
    )

    pageSize: int = Field(
        default=10,
        ge=1,
        le=100
    )

    sortBy: str | None = None

    sortOrder: str = Field(
        default="desc"
    )

    debug: bool = False