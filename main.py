from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book Management API")

# Data model for a Book
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# In-memory database (a simple Python list)
books_db: list[Book] = [
    Book(id=1, title="The Hobbit", author="J.R.R. Tolkien", year=1937),
    Book(id=2, title="1984", author="George Orwell", year=1949),
]

@app.get("/")
def home():
    return {"message": "Welcome to the Book API! Go to /docs to test it."}

# 1. Get all books
@app.get("/books", response_model=list[Book])
def get_books():
    return books_db

# 2. Get a single book by ID
@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for book in books_db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

# 3. Add a new book
@app.post("/books", response_model=Book)
def add_book(new_book: Book):
    for book in books_db:
        if book.id == new_book.id:
            raise HTTPException(status_code=400, detail="Book ID already exists")
    books_db.append(new_book)
    return new_book

# 4. Delete a book
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books_db):
        if book.id == book_id:
            books_db.pop(index)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=404, detail="Book not found")
