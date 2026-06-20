from pydantic import BaseModel, Field

class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Заголовок заметки")
    content: str = Field(..., min_length=1, description="Содержимое заметки")

class NoteUpdate(BaseModel):
    title: str
    content: str

class Note(BaseModel):
    id: int
    title: str
    content: str