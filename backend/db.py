from typing import Annotated
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from sqlmodel import SQLModel, Session, create_engine

sqlite_name = "giras.db"
sqlite_url = f"sqlite:///{sqlite_name}"

engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

@asynccontextmanager
async def create_all_table(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]