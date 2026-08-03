"""Notes API — agent'ların üzerinde çalıştığı örnek uygulama."""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, model_validator

app = FastAPI(title="Notes API")


class NoteIn(BaseModel):
    title: str
    body: str = ""


class Note(NoteIn):
    id: int


class NoteUpdate(BaseModel):
    """PATCH gövdesi — yalnızca gönderilen alanlar güncellenir."""

    title: str | None = None
    body: str | None = None

    @model_validator(mode="after")
    def _require_at_least_one_field(self) -> "NoteUpdate":
        provided = {name: getattr(self, name) for name in self.model_fields_set}
        if not provided:
            raise ValueError("en az bir alan gönderilmeli: title veya body")
        if any(value is None for value in provided.values()):
            raise ValueError("gönderilen alanlar null olamaz")
        return self


_notes: dict[int, Note] = {}
_next_id = 1


def reset_state() -> None:
    """Test izolasyonu için in-memory state'i sıfırlar."""
    global _next_id
    _notes.clear()
    _next_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/notes", status_code=201)
def create_note(data: NoteIn) -> Note:
    global _next_id
    note = Note(id=_next_id, **data.model_dump())
    _notes[note.id] = note
    _next_id += 1
    return note


@app.get("/notes")
def list_notes(
    q: str | None = Query(default=None, description="Başlıkta aranacak metin"),
) -> list[Note]:
    notes = list(_notes.values())
    if q is None:
        return notes
    needle = q.lower()
    return [note for note in notes if needle in note.title.lower()]


@app.get("/notes/{note_id}")
def get_note(note_id: int) -> Note:
    if note_id not in _notes:
        raise HTTPException(status_code=404, detail="note not found")
    return _notes[note_id]


@app.patch("/notes/{note_id}")
def update_note(note_id: int, data: NoteUpdate) -> Note:
    if note_id not in _notes:
        raise HTTPException(status_code=404, detail="note not found")
    updated = _notes[note_id].model_copy(
        update=data.model_dump(exclude_unset=True)
    )
    _notes[note_id] = updated
    return updated


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int) -> None:
    if note_id not in _notes:
        raise HTTPException(status_code=404, detail="note not found")
    del _notes[note_id]
