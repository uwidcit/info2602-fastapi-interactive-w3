from sqlmodel import Field, SQLModel
from typing import Optional

class Token(SQLModel):
    access_token: str
    token_type: str


class User(SQLModel, table=True):
    id: Optional[int] =  Field(default=None, primary_key=True)
    username:str = Field(index=True, unique=True)
    email:str = Field(index=True, unique=True)
    password:str