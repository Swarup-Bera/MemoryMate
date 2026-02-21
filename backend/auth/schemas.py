from pydantic import BaseModel
from datetime import datetime,date
from typing import Optional
from .enums import Category

class UserBase(BaseModel):
    email:str
    username:str
    name:str
    dob:Optional[date]=None
    gender:str
    category:Category
    bio:Optional[str]=None
    location:Optional[str]=None
    profile_pic:Optional[str]=None

class UserCreate(UserBase):
    password:str

class UserUpdate(BaseModel):
    email:str
    username:str
    name:str
    dob:Optional[date]=None
    gender:str
    bio:Optional[str]=None
    location:Optional[str]=None
    profile_pic:Optional[str]=None

class User(UserBase):
    id:int
    created_dt: datetime

    class Config:
        from_attributes = True

class ChangePassword(BaseModel):
    old_password: str
    new_password: str

