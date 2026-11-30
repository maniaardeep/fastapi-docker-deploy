from sqlalchemy.orm import Session

from app.models import User
from app.schemas import UserCreate, UserUpdate
from app.security import hash_password


def create_user(db: Session, user: UserCreate):

    db_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session, skip=0, limit=10):

    return (
        db.query(User)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_user(db: Session, user_id: int):

    return db.query(User).filter(
        User.id == user_id
    ).first()


def update_user(db: Session, user_id: int, user_data: UserUpdate):

    db_user = get_user(db, user_id)

    if not db_user:
        return None

    update_data = user_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)

    return db_user


def delete_user(db: Session, user_id: int):

    db_user = get_user(db, user_id)

    if not db_user:
        return False

    db.delete(db_user)
    db.commit()

    return True