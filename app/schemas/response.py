from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    error_code: int = 0
    msg: str = ""
    data: T


def api_response(
    data: T,
    error_code: int = 0,
    msg: str = "",
) -> ApiResponse[T]:
    return ApiResponse(error_code=error_code, msg=msg, data=data)


def success_response(data: T, msg: str = "") -> ApiResponse[T]:
    return api_response(data=data, msg=msg)
