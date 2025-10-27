import re
import pydantic


class BookNotAvailable(Exception):
    def __init__(self):
        super().__init__("Книга не доступна.")


def log_operation(func):
    def _inner(*args, **kwargs):
        print(f'Выполняется функция {func} с параметрами {args} {kwargs}')
        return func(*args, **kwargs)

    return _inner


class Book(pydantic.BaseModel):
    title: str
    author: str
    year: int
    available: bool
    categories: list[str]


class User(pydantic.BaseModel):
    name: str
    email: str
    membership_id: str

    @pydantic.field_validator('email', mode='before')
    @classmethod
    def validate_email(cls, v) -> str:
        if not isinstance(v, str):
            raise ValueError('Поле email должно быть строковым')
        if re.search(r'[a-zA-Z0-9.\-_]+@[a-zA-Z0-9.\-_]+\.[a-zA-Z0-9.\-_]+', v) is None:
            raise ValueError('Поле email имеет некорректный формат.')
        return v


def add_book(container: list, b: Book) -> None:
    container.append(b)


def find_book(container: list, b: Book) -> int:
    return container.index(b)


def is_book_borrow(b: Book) -> bool:
    if not b.available:
        raise BookNotAvailable()
    return True


@log_operation
def return_book(b: Book) -> None:
    b.available = True


class Library(pydantic.BaseModel):
    books: list[Book]
    users: list[User]

    @pydantic.computed_field
    def total_books(self) -> int:
        return len(self.books)


if __name__ == "__main__":
    b = Book(title='Война и мир', author='Толстой', year=1800, available=True, categories=[])
    return_book(b)
