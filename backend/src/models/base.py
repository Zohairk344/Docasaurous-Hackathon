from pydantic import BaseModel
from typing import Generic, TypeVar

DataT = TypeVar("DataT")

class APIResponse(BaseModel, Generic[DataT]):
    status: str = "success"
    message: str | None = None
    data: DataT | None = None

class ErrorResponse(BaseModel):
    status: str = "error"
    message: str
    details: dict | None = None
