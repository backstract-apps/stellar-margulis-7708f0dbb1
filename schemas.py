from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    username: str
    email: str
    password: str
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    updated_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    username: str = Field(..., max_length=50)
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=100)
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=100)
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
