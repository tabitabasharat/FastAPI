from fastapi import FastAPI
from pydantic import BaseModel

books = [
    {
        "id": 1,
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "publish_date": "1988-01-01"
    },
    {
        "id": 2,
        "title": "The God of Small Things",
        "author": "Arundhati Roy",
        "publish_date": "1997-04-04"
    },
    {
        "id": 3,
        "title": "The White Tiger",
        "author": "Aravind Adiga",
        "publish_date": "2008-01-01"
    },
    {
        "id": 4,
        "title": "The Palace of Illusions",
        "author": "Chitra Banerjee Divakaruni",
        "publish_date": "2008-02-12"
    }
]

app = FastAPI()

@app.get('/book')
def get_book():
    return books

class Book(BaseModel):
    id:int
    title:str
    author:str
    publish_date:str

@app.post("/book")
def create_book(book: Book):
    books.append(book.dict())
    return book
    # return {
    #     "id": book.id
    #     "title":book.title
    #     "author":book.author
    #     "pulish_date":book.publish_date
    # }
