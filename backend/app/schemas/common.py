from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    code: int
    message: str
    data: T

    @classmethod
    def success(cls, data: T) -> "ApiResponse[T]":
        return cls(code=0, message="success", data=data)
