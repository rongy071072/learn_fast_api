from fastapi import APIRouter, Depends
from app.models.user import User
from app.db.session import get_session
from sqlmodel import Session, select

router = APIRouter(prefix="/users")

@router.get("/get")
def get_users(session:Session = Depends(get_session)):
    statement=select(User).where(User.age > 1)
    users = session.exec(statement).all()
    return users


@router.post("/add")
def add_user(user: User,session:Session = Depends(get_session)):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user
    