from app.models.note import Note
from app.utils.custom_exception import NoteNotFoundException


class NoteRepository:

    def create_note(self, db, note_data):

        new_note = Note(
            title=note_data.title,
            content=note_data.content,
            important=note_data.important,
            rating=note_data.rating,
            tags=",".join(note_data.tags) if note_data.tags else "",
            author_name=note_data.author.name,
            author_email=note_data.author.email
        )

        db.add(new_note)
        db.commit()
        db.refresh(new_note)

        return new_note


    def get_all_notes(self, db):

        return db.query(Note).all()


    def get_note_by_id(
            self,
            db,
            note_id
    ):

        note = db.query(
            Note
        ).filter(
            Note.id == note_id
        ).first()

        if not note:

            raise NoteNotFoundException()

        return note


    def update_note(
            self,
            db,
            note_id,
            note_data
    ):

        note = db.query(
            Note
        ).filter(
            Note.id == note_id
        ).first()

        if not note:

            raise NoteNotFoundException()

        note.title = note_data.title
        note.content = note_data.content
        note.important = note_data.important
        note.rating = note_data.rating
        note.tags = ",".join(note_data.tags)
        note.author_name = note_data.author.name
        note.author_email = note_data.author.email

        db.commit()
        db.refresh(note)

        return note


    def delete_note(
            self,
            db,
            note_id
    ):

        note = db.query(
            Note
        ).filter(
            Note.id == note_id
        ).first()

        if not note:

            raise NoteNotFoundException()

        db.delete(note)

        db.commit()

        return {
            "message": "Deleted successfully"
        }