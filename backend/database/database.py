from typing import Optional, Literal
from sqlmodel import Field, Session, SQLModel, create_engine

# Saved posts

class SavedItem (SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str # There must be a title
    media_type: str
    year: Optional[str] = None # Optional to put in a value
    cover_url: Optional[str] = None
    status: Literal["Vill se", "Har sett"] = "Vill se"
    rating: Optional[int] = None
    review: Optional[str] = None
    added_by: Literal["Sara", "Linda"] = "Sara"

# Creating SQLite database file
sqlite_url = "sqlite:///morkerarkivet.db"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

# automatic creation of table at start
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

#
def get_session():
    with Session(engine) as session:
        yield session