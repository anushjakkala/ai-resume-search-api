class ApplicationException(
    Exception
):

    def __init__(
        self,
        message: str,
        code: str,
        status_code: int = 400
    ):
        self.message = message
        self.code = code
        self.status_code = status_code


class ValidationException(
    ApplicationException
):

    def __init__(
        self,
        message: str
    ):
        super().__init__(
            message=message,
            code="VALIDATION_ERROR",
            status_code=400
        )


class LLMException(
    ApplicationException
):

    def __init__(
        self,
        message: str
    ):
        super().__init__(
            message=message,
            code="LLM_ERROR",
            status_code=500
        )


class DatabaseException(
    ApplicationException
):

    def __init__(
        self,
        message: str
    ):
        super().__init__(
            message=message,
            code="DATABASE_ERROR",
            status_code=500
        )