from DataBase.Database import Model
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship


class Author(Model):

    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    surname = Column(String, nullable=True)
    patronymic = Column(String, nullable=True)
    books = relationship("Book", back_populates='author', cascade="all, delete-orphan")

class Book(Model):

    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    author_id = Column(Integer, ForeignKey('authors.id'))
    pages = Column(Integer)
    author = relationship("Author", back_populates="books")