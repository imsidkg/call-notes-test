import sqlite3
from contextlib import closing
from fastapi import FastAPI

DB_PATH = "data/calls.db"
app = FastAPI()


def connect():
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS calls (id INTEGER PRIMARY KEY, caller TEXT, note TEXT)")
    return db


@app.get("/")
def status():
    return {"service": "call-notes", "status": "ok"}


@app.get("/calls")
def list_calls():
    with closing(connect()) as db:
        return [{"id": i, "caller": c, "note": n} for i, c, n in db.execute("SELECT id, caller, note FROM calls")]


@app.post("/calls")
def add_call(call: dict):
    with closing(connect()) as db, db:
        db.execute("INSERT INTO calls (caller, note) VALUES (?, ?)", (call["caller"], call["note"]))
    return {"saved": True}
