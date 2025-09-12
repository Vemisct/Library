from fastapi import Depends, FastAPI, HTTPException, Query, Request, Path, Form
from sqlalchemy.orm import Session
from DataBase.Crud import *
from DataBase.Models import *
from DataBase.Validations import *
from DataBase.Database import SessionL, engine, Model
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from typing import Optional

templates = Jinja2Templates(directory='Templates')

app = FastAPI()
Model.metadata.create_all(bind=engine)

def get_database_session():
    db = SessionL()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
def homepage(request: Request, db: Session = Depends(get_database_session)):
    authors = read_all_authors(db)
    return templates.TemplateResponse('Main.html', {'request': request, 'authors': authors})

@app.get("/author/create")
def create_author_page(request: Request):
    return templates.TemplateResponse('Creator.html', {'request': request})

@app.post("/author/create")
def create_author_route(name: str = Form(...), surname: str = Form(...), db: Session = Depends(get_database_session)):
    author_main = AuthorMain(name=name, surname=surname)
    create_author(db, author_main)
    return RedirectResponse(url='/authors', status_code=303)

@app.get("/authors")
def authors_list_api(request: Request, limit: int = 100, db: Session = Depends(get_database_session)):
    authors = read_all_authors(db, limit)
    return templates.TemplateResponse('AuthorList.html', {'request': request, 'authors': authors})

@app.get("/select-authors")
def authors_list_page(request: Request, query: Optional[str] = None, db: Session = Depends(get_database_session)):
    authors = read_all_authors(db, query=query)
    
    return templates.TemplateResponse(
        "AuthorList.html", 
        {"request": request, "authors": authors}
    )

@app.get("/authors/{author_id}", response_class=HTMLResponse)
def author_detail_page(request: Request, author_id: int = Path(..., gt=0), db: Session = Depends(get_database_session)):
    author = read_author_with_books(db, author_id)
    if not author:
        raise HTTPException(status_code=404, detail="Author not found.")
    return templates.TemplateResponse('ABoutAuthor.html', {'request': request, 'author': author})

@app.post("/author/delete/{author_id}")
def delete_author_api(author_id: int = Path(gt=0), db: Session = Depends(get_database_session)):
    delete_author(db, author_id)
    return RedirectResponse(url="/authors", status_code=303)

@app.post("/book/create/{author_id}")
def create_book_route(author_id: int, name: str = Form(...), pages: int = Form(...), db: Session = Depends(get_database_session)):
    book_main = BookMain(name=name, pages=pages)
    create_book(db, book_main, author_id)
    return RedirectResponse(url=f'/authors/{author_id}', status_code=303)

@app.get('/book/create/{author_id}', response_class=HTMLResponse)
def create_book_api(request: Request, author_id: int):
    return templates.TemplateResponse('Creative.html', {"request": request, "author": author_id})

@app.get("/books/{author_id}")
def books_by_author_page(request: Request, author_id: int = Path(gt=0), db: Session = Depends(get_database_session)):
    books = read_books_by_author(db, author_id)
    return templates.TemplateResponse('BookList.html', {'request': request, 'books': books})
    
@app.get("/books")
def books_list_page(request: Request, db: Session = Depends(get_database_session), limit: int = 100):
    books = read_all_books(db, limit)
    return templates.TemplateResponse('BookList.html', {'request': request, 'books': books})

@app.post("/book/delete/{id}")
def delete_book_route(id: int, db: Session = Depends(get_database_session)):
    delete_book(db, id)
    return RedirectResponse(url="/books", status_code=303)