from sqlalchemy.orm import Session
from app.core.security import verify_password, create_access_token

from app.database.crud import create_user, get_user_by_email
from app.schemas.user import UserCreate
from app.core.security import hash_password


def register_user(db: Session, user: UserCreate):
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        raise ValueError("Email already registered")

    hashed_password = hash_password(user.password)

    return create_user(
        db=db,
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
    )

def login_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)

    if not user:
        raise ValueError("Invalid email or password")

    if not verify_password(password, user.hashed_password):
        raise ValueError("Invalid email or password")

    token = create_access_token(
        {"sub": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }