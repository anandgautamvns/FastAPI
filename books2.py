from typing import Optional

from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    category: str
    rating: int
    published_date: int

    def __init__(self, id, title, author, category, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.category = category
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    id: Optional[int] = Field(description="id is not needed to create request", default=None)
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    category: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=-1, lt=6)
    published_date: int  = Field(gt=1999, lt=2031, default=2012)

    model_config = {
        "json_schema_extra" : {
            "example": {
                "title": "My first book",
                "author": "author1",
                "category": "category1",
                "rating": 1,
                "published_date": 2012
            }
        }
    }


BOOKS = [
    Book(id=1, title="My first book", author="author1", category="Scinece", rating=1, published_date = 2012),
    Book(id=2, title="My Second book", author="author2", category="Math", rating=5, published_date = 2017),
    Book(id=3, title="My Third book", author="author3", category="History", rating=4, published_date = 2012),
    Book(id=4, title="My fourth book", author="author4", category="Scinece", rating=1, published_date = 2019),
    Book(id=5, title="My Fifth book", author="author5", category="English", rating=10, published_date = 2010),
    Book(id=6, title="My Six book", author="author6", category="Math", rating=3, published_date = 2014)
]

@app.get('/books', status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get('/books/{id}', status_code=status.HTTP_200_OK)
async def read_book_by_id(id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == id:
            return book

    raise HTTPException(status_code=404, detail="Book not found")

@app.get('/books/', status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating: int = Query(gt=0, lt=6)):
    books_to_return = []
    for book in BOOKS:
        if book.rating == rating:
            books_to_return.append(book)
    return books_to_return

@app.get('/books/publish/', status_code=status.HTTP_200_OK)
async def read_book_by_published_date(published_date: int = Query(gt=1999, lt=2031)):
    books_to_return = []
    for book in BOOKS:
        if book.published_date == published_date:
            books_to_return.append(book)
    return books_to_return

@app.post('/books/create_book', status_code=status.HTTP_201_CREATED)
async def create_book(request: BookRequest):
    new_book = Book(**request.model_dump())
    BOOKS.append(find_book_by_id(new_book))

@app.put('/books/update_book', status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    change_book = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            change_book = True
    if not change_book:
        raise HTTPException(status_code=404, detail="Book not found")

@app.delete('/books/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book_by_id(id: int = Path(gt=0)):
    change_book = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == id:
            BOOKS.pop(i)
            change_book = True
            break
    if not change_book:
        raise HTTPException(status_code=404, detail="Book not found")

def find_book_by_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book

