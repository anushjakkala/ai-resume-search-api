from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.logger import logger
from app.core.custom_exceptions import (
    ApplicationException
)


async def global_exception_handler(
    request: Request,
    exc: Exception
):

    if isinstance(
        exc,
        ApplicationException
    ):

        logger.warning(
            f"{exc.code}: {exc.message}"
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": {
                    "message": exc.message,
                    "code": exc.code
                }
            }
        )

    logger.exception(
        f"Unhandled Exception: {str(exc)}"
    )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "message": "Internal Server Error",
                "code": "INTERNAL_ERROR"
            }
        }
    )