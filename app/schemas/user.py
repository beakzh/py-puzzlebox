"""
接口输入输出模型。
"""

from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    name: str
    age: int


class UserUpdate(BaseModel):
    id: int
    name: str
    age: int


class UserDelete(BaseModel):
    id: int


class UserOut(BaseModel):
    id: int
    name: str
    age: int

    model_config = ConfigDict(from_attributes=True)


class UserPageOut(BaseModel):
    items: list[UserOut]
    total: int
    page: int
    page_size: int
