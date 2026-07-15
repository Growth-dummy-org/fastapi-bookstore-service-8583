from pydantic import BaseModel


class Bookstore(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
