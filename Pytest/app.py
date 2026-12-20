#here we have mini app with databases, logics and so on without any connections
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session

SQLALCHEMY_DATABASE_URL = "sqlite:///./prod.db" #our working database
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 1. Model of SQLAlchemy
class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)

# 2. Зависимость БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 3. Pydantic-scheme
class BookCreate(BaseModel):
    title: str

app = FastAPI()

# 4. Эндпоинты
@app.post("/books/", status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = Book(title=book.title)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return {"id": db_book.id, "title": db_book.title}

@app.get("/books/")
def read_books(db: Session = Depends(get_db)):
    books = db.query(Book).all()
    return [{"id": b.id, "title": b.title} for b in books]
