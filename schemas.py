from pydantic import BaseModel, ConfigDict, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1)


class NoteOut(BaseModel):
    id: int
    title: str
    text: str

    model_config = ConfigDict(from_attributes=True)
