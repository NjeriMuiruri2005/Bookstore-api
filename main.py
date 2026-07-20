from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlmodel import SQLModel, select, Session
from typing import List, Optional
from database.session import engine, get_session
from models.book import Book, BookCreate, BookUpdate

app = FastAPI(
    title="Bookstore Inventory API - C027-01-0888/2024",  # <-- Replace with your exact registration number
    description="API to manage a bookstore's inventory.",
    version="1.0.0"
)
@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(*, session: Session = Depends(get_session), book: BookCreate):
    db_book = Book.model_validate(book)
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@app.get("/books", response_model=List[Book])
def list_books(*, session: Session = Depends(get_session)):
    books = session.exec(select(Book)).all()
    return books

@app.get("/books/search", response_model=List[Book])
def search_books(
    *, 
    session: Session = Depends(get_session), 
    title: Optional[str] = None, 
    author: Optional[str] = None
):
    query = select(Book)
    if title:
        query = query.where(Book.title.ilike(f"%{title}%"))
    if author:
        query = query.where(Book.author.ilike(f"%{author}%"))
    return session.exec(query).all()

@app.get("/books/{book_id}", response_model=Book)
def get_book_by_id(*, session: Session = Depends(get_session), book_id: int):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.patch("/books/{book_id}", response_model=Book)
def update_book(*, session: Session = Depends(get_session), book_id: int, book_update: BookUpdate):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    update_data = book_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)
        
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(*, session: Session = Depends(get_session), book_id: int):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(book)
    session.commit()
    return None

@app.get("/", include_in_schema=False)
def hidden_root():
    return {"status": "healthy"}