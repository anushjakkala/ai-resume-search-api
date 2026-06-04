from fastapi import FastAPI

from app.api.v1.search import (
    router as search_router
)

from app.core.exceptions import (
    global_exception_handler
)
from app.core.database import (
    mongodb
)

app = FastAPI(
    title="Resume Search API",
    version="1.0.0"
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

app.include_router(
    search_router,
    prefix="/api/v1",
    tags=["Resume Search"]
)


@app.get("/")
def health_check():

    return {
        "api": "up",
        "mongodb":
            "up"
            if mongodb.health_check()
            else "down",
        "version": "1.0.0"
    }