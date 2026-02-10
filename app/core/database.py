from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.orm import declarative_base
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+asyncmy://oms_user:oms_pass@127.0.0.1/oms_db"

)

engine = create_async_engine(
    DATABASE_URL,
    echo=True,   # logs SQL → VERY useful while learning
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

Base = declarative_base()
