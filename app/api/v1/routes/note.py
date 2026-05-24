from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.note import NoteCreate
from app.services.note_service import NoteService
from app.dependencies.database_dependency import get_db


router = APIRouter()

note_service = NoteService()


@router.post("/notes")
def create_note(
        note: NoteCreate,
        db: Session = Depends(get_db)
):

    return note_service.create_note(
        db,
        note
    )


@router.get("/notes")
def get_all_notes(
        db: Session = Depends(get_db)
):

    return note_service.get_all_notes(
        db
    )


@router.get("/notes/{note_id}")
def get_note(
        note_id: int,
        db: Session = Depends(get_db)
):

    return note_service.get_note_by_id(
        db,
        note_id
    )


@router.put("/notes/{note_id}")
def update_note(
        note_id: int,
        note: NoteCreate,
        db: Session = Depends(get_db)
):

    return note_service.update_note(
        db,
        note_id,
        note
    )


@router.delete("/notes/{note_id}")
def delete_note(
        note_id: int,
        db: Session = Depends(get_db)
):

    return note_service.delete_note(
        db,
        note_id
    )