from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[3]

# Database location
DATABASE_PATH = BASE_DIR / "data" / "database.db"

# Create database engine
engine = create_engine(
    f"sqlite:///{DATABASE_PATH}",
    connect_args={"check_same_thread": False}
)

# Base class for database models
class Base(DeclarativeBase):
    pass