from pydantic import BaseModel
from typing import Optional

class MovieBase(BaseModel):
    title: str
    description: Optional[str] = None
    watched: bool = False

class MovieCreate(MovieBase):
    pass

class MovieUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    watched: Optional[bool] = None

class MovieRead(MovieBase):
    id: int

    class Config:
      from_attributes = True

