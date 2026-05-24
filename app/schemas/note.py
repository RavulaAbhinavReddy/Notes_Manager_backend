from pydantic import BaseModel, Field
from typing import Optional


class Author(BaseModel):
    name: str
    email: str


class NoteCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=50
    )

    content: str = Field(
        min_length=5
    )

    important: bool = False

    rating: int = Field(
        gt=0,
        lt=6
    )

    tags: Optional[list[str]] = None

    author: Author