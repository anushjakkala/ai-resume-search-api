from fastapi import APIRouter

from app.models.request_models import (
    SearchRequest
)

from app.services.search_service import (
    search_service
)

router = APIRouter()


@router.post("/search")
def search_resumes(
    request: SearchRequest
):

    return search_service.search(
    query=request.query,
    page_number=request.pageNumber,
    page_size=request.pageSize,
    sort_by=request.sortBy,
    sort_order=request.sortOrder,
    debug=request.debug
)