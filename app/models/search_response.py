from pydantic import BaseModel


class SearchResponse(BaseModel):

    pageNumber: int

    pageSize: int

    totalCount: int

    resumes: list