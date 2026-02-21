from sqlalchemy import Column, Integer, String , DateTime, Date,Enum
from datetime import datetime
from ..database import Base
from .enums import Category

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    name = Column(String)
    hashed_password = Column(String,nullable=False)
    created_dt = Column(DateTime, default=datetime.utcnow)


    dob = Column(Date)
    category = Column(Enum(Category))
    gender = Column(String)
    profile_pic = Column(String)
    bio = Column(String)
    location = Column(String)