from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

notes = [
    {
        "id": 1,
        "topic": "Variable",
        "tags": ["python", "basic"],
        "learned": True
    },
    {
        "id": 2,
        "topic": "Loop",
        "tags": ["python", "basic"],
        "learned": False
    },
    {
        "id": 3,
        "topic": "Condition",
        "tags": ["easy", "if-else"],
        "learned": True
    },
    {
        "id": 4,
        "topic": "OOP",
        "tags": ["Modern python", "Advance"],
        "learned": False
    },
]

class Note(BaseModel):
    topic: str
    tags: list[str] | None = []
    learned: bool | None = None

class NoteUpdate(BaseModel):
    topic: str | None = None
    tags: list[str] | None = None
    learned: bool | None = None

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to the Learning Notebook API!"}

@app.get("/notes")
def get_notes():
    return notes

@app.get("/notes/learned")
def get_learned():
    notesAll = []
    for note in notes:
        if note["learned"] == True:
            notesAll.append(note)
    return notesAll

@app.get("/notes/stat")
def get_notes_stat_with_tags():
    tag_count = {}
    for note in notes:
        for tag in note["tags"]:
            tag_count[tag] = tag_count.get(tag, 0) + 1
    return tag_count

@app.get("/notes/{note_id}")
def get_note_by_id(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@app.get("/notes/tag/{tag}")
def find_note_with_tag(tag: str):
    for note in notes:
        if tag in note["tags"]:
            return note
    raise HTTPException(status_code=404, detail="No note found with the given tag")

@app.post("/add_note", status_code=201)
def add_note(note: Note):
    for existing_note in notes:
        if existing_note["topic"] == note.topic: #note is pydentic thats why we can access topic directly
            raise HTTPException(status_code=409, detail="Note with the same topic already exists")
    new_id = 1
    for existing_note in notes:
        if existing_note["id"] >= new_id:
            new_id = existing_note["id"] + 1
    new_node = {
        "id": new_id,
    }
    new_node.update(note.model_dump())
    notes.append(new_node)
    return new_node

@app.patch("/update_note/{note_id}")
def update_note(note_id: int, note_update: NoteUpdate):
    for note in notes:
        if note["id"] == note_id:
            note.update(note_update.model_dump(exclude_unset=True))
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@app.delete("/delete_note/{note_id}", status_code=204)
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return
    raise HTTPException(status_code=404, detail="Note not found")

