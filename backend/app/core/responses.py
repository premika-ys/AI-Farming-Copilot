from app.schemas.response import ApiResponse


def success_response(message: str, data=None):
    return ApiResponse(
        success=True,
        message=message,
        data=data,
    )


def error_response(message: str):
    return ApiResponse(
        success=False,
        message=message,
        data=None,
    )