import pydantic


class Book(pydantic.BaseModel):
    title: str
    author: str
    year: int
    available: bool

