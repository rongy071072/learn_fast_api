from typing import Generator
from sqlmodel import SQLModel, create_engine, Session
from app.core.config import settings
# 导入所有模型以确保 create_all 能找到它们
from app.models.user import User 

engine = create_engine(settings.DATABASE_URL, echo=True)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
