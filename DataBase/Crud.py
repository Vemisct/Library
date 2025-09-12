from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from DataBase.Models import *
from DataBase.Validations import *

def read_author(session: Session, id: int):
    author = session.query(Author).filter(Author.id == id).first()
    if author is None:
        raise HTTPException(status_code=404, detail="Author is not found.")
    return author

def read_author_with_books(session: Session, author_id: int):
    author = session.query(Author).options(joinedload(Author.books)).filter(Author.id == author_id).first()
    return author

def read_all_authors(session: Session, limit: int = 100, query: str = None):
    authors_query = session.query(Author).options(joinedload(Author.books))
    
    if query:
        authors_query = authors_query.filter(Author.name.ilike(f"%{query}%"))
    
    authors = authors_query.limit(limit).all()
    return authors

def create_author(session: Session, author: AuthorMain):
    creator = Author(name=author.name, surname=author.surname)
    session.add(creator)
    session.commit()
    session.refresh(creator)
    return creator

def delete_author(session: Session, id: int):
    author = session.query(Author).filter(Author.id == id).first()
    if author is None:
        raise HTTPException(status_code=404, detail="Author is not found.")
    session.delete(author)
    session.commit()
    return {"message": "Author is delete."}

def read_books_by_author(session: Session, author_id: int):
    author_check = session.query(Author).filter(Author.id == author_id).first()
    if author_check is None:
        raise HTTPException(status_code=404, detail="Author is not found.")
    
    books = session.query(Book).filter(Book.author_id == author_id).all()
    if not books:
        raise HTTPException(status_code=404, detail="This author doesn't have any books.")
    return books

def read_all_books(session: Session, limit: int = 100):
    books = session.query(Book).limit(limit).all()
    return books

def create_book(session: Session, book: BookMain, author_id: int):
    author_check = session.query(Author).filter(Author.id == author_id).first()
    if author_check is None:
        raise HTTPException(status_code=404, detail="Author is not found.")

    created_book = Book(name=book.name, pages=book.pages, author_id=author_id)
    session.add(created_book)
    session.commit()
    session.refresh(created_book)
    return created_book

def delete_book(session: Session, id: int):
    book = session.query(Book).filter(Book.id == id).first()
    if book is None:
        raise HTTPException(status_code=404, detail="Book is not found.")
    session.delete(book)
    session.commit()
    return {"message": "Book is delete."}