
import sqlite3
from pathlib import Path
from typing import Literal
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
DB_PATH = Path(__file__).resolve().parent / "notes.db"
app = FastAPI(title="Notes and Messages API")
def init_db(db_path=DB_PATH):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        content TEXT NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role TEXT NOT NULL,
        content TEXT NOT NULL
    )
    """)
    connection.commit()
    connection.close()
def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()
class NoteIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
class MessageIn(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)
init_db()
@app.post("/notes", status_code=201)
def create_note(note: NoteIn, db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (note.title, note.content)
    )
    db.commit()
    return {
        "id": cursor.lastrowid,
        "title": note.title,
        "content": note.content
    }
@app.get("/notes")
def get_notes(db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM notes")
    return [dict(row) for row in cursor.fetchall()]
@app.get("/notes/{note_id}")
def get_note(note_id: int, db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    )
    note = cursor.fetchone()
    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    return dict(note)
@app.put("/notes/{note_id}")
def update_note(
    note_id: int,
    note: NoteIn,
    db=Depends(get_db)
):
    cursor = db.cursor()
    cursor.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (note.title, note.content, note_id)
    )
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    return {
        "message": "Note updated successfully"
    }
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db=Depends(get_db)):
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    return {
        "message": "Note deleted successfully"
    }
@app.post("/messages", status_code=201)
def create_message(message: MessageIn, db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO messages (role, content) VALUES (?, ?)",
        (message.role, message.content)
    )
    db.commit()
    return {
        "id": cursor.lastrowid,
        "role": message.role,
        "content": message.content
    }
@app.get("/messages")
def get_messages(db=Depends(get_db)):
    cursor = db.cursor()

    cursor.execute("SELECT * FROM messages")

    return [dict(row) for row in cursor.fetchall()]
