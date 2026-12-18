from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {"id": 1, "title": "My first book", "author": "author1", "category": 'Science'},
    {"id": 2, "title": "My second book", "author": "author2", "category": 'Math'},
    {"id": 3, "title": "My third book", "author": "author3", "category": 'History'},
    {"id": 4, "title": "My fourth book", "author": "author4", "category": 'English'},
    {"id": 5, "title": "My fifth book", "author": "author5", "category": 'Science'},
    {"id": 6, "title": "My sixth book", "author": "author6", "category": 'Math'},
]
@app.get('/books')
async def read_all_books():
    return BOOKS

@app.get('/books/{book_title}')
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book

@app.get('/books/')
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get('/books/byauthor/')
async def get_books_by_author(author: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)
    return books_to_return
@app.get('/books/{author}/')
async def read_author_category_by_query(author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

@app.post('/books/create_book')
async def create_book(new_book = Body()):
    BOOKS.append(new_book)

@app.put('/books/upate_book')
async def update_book(update_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == update_book.get('title').casefold():
            BOOKS[i].update(update_book)

@app.delete('/books/delete_book/{book_id}')
async def delete_book(book_id: int):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('id') == book_id:
            BOOKS.pop(i)

