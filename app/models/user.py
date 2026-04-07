from sqlmodel import SQLModel,Field

class User(SQLModel,table=True):
    id: int=Field(default=None,primary_key=True)
    name: str
    age: int
    gender: str
    address: str
    email: str
    qq: int