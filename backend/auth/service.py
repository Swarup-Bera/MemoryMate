from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError
from datetime import datetime, timedelta
from .schemas import UserCreate,UserUpdate
from .models import User
from ..database import get_db

bcrypt_context = CryptContext(schemes=["bcrypt"],deprecated='auto')
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="/v1/auth/token")
SECRET_KEY = "amarlokanochabi"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINS = 60 * 24 * 30

async def existing_user(db: Session, username: str, email: str):
    return db.query(User).filter(
        (User.username == username) | (User.email == email)
    ).first()


async def create_access_token(username: str,id: int):
    encode = {"sub":username,"id":id}
    expires = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINS)
    encode.update({"exp":expires})
    return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHM)

async def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_bearer)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        user_id: int = payload.get("id")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )

        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        return user

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    
async def get_user_from_user_id(db:Session, user_id:int):
    return db.query(User).filter(User.id == user_id).first()

async def create_user(db:Session, user:UserCreate):
    db_user = User(
        email=user.email.lower().strip(),
        username = user.username,
        hashed_password = bcrypt_context.hash(user.password),
        dob = user.dob or None,
        gender = user.gender or None,
        category = user.category,
        bio = user.bio or None,
        location = user.location or None,
        profile_pic = user.profile_pic or None,
        name = user.name or None,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


async def authenticate(db: Session, username: str, password: str):
    db_user = db.query(User).filter(User.username == username).first()
    if not db_user:
        return None
    if not bcrypt_context.verify(password, db_user.hashed_password):
        return None
    return db_user


async def update_user(db:Session, db_user:User,user_update:UserUpdate):
    db_user.bio = user_update.bio or db_user.bio
    db_user.name = user_update.name or db_user.name
    db_user.dob = user_update.dob or db_user.dob
    db_user.gender = user_update.gender or db_user.gender
    db_user.location = user_update.location or db_user.location
    db_user.profile_pic = user_update.profile_pic or db_user.profile_pic
    db_user.email = user_update.email or db_user.email
    db_user.username = user_update.username or db_user.username

    db.commit()

async def change_password(
    db: Session,
    user: User,
    old_password: str,
    new_password: str
):
    # Verify old password
    if not bcrypt_context.verify(old_password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Old password is incorrect"
        )

    # Hash & update new password
    user.hashed_password = bcrypt_context.hash(new_password)
    db.commit()

async def delete_user(db: Session, user: User):
    db.delete(user)
    db.commit()
