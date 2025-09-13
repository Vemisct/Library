from pydantic import BaseModel, Field
from typing import Optional


class BookMain(BaseModel):

    name: str = Field(min_length=3, max_length=100)
    pages: int = Field(gt=10, lt=1000)


class BookDB(BookMain):

    id: int
    author_id: int


    class Config:

        from_attributes = True


class AuthorMain(BaseModel):

    name: str = Field(min_length=1, max_length=25)
    surname: Optional[str] = Field(None, max_length=25)
    patronymic: Optional[str] = Field(None, max_length=40) 


class AuthorDB(AuthorMain):

    id: int
    books: list[BookDB] = []


    class Config:

        from_attributes = True