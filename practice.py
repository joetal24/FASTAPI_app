from fastapi import FastAPI

app = FastAPI()

BOOKS = [
    {"title":"One",'author':'One','catergory':'science'},
    {"title":"Two",'author':'Two','catergory':'science'},
    {"title":"Three",'author':'Three','catergory':'action'},
    {"title":"Four",'author':'Four','catergory':'action'},
]


@app.get("/books")
async def read_all_books():
        return BOOKS
    
@app.get("/books/{title}")
async def read_all_books(title):
        for book in BOOKS:
                if book.get('title').casefold() == title.casefold():
                    return book