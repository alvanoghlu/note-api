from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from auth import verify_token
from database import Base, engine, get_db
from models import Note
from schemas import NoteCreate, NoteOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Note API")


@app.post("/notes", response_model=NoteOut, status_code=201)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    new_note = Note(
        title=note.title,
        text=note.text,
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


@app.get(
    "/notes",
    response_model=list[NoteOut],
    dependencies=[Depends(verify_token)],
)
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()
