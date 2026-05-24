from app.repositories.note_repository import NoteRepository


class NoteService:

    def __init__(self):

        self.repository = NoteRepository()


    def create_note(
            self,
            db,
            note_data
    ):

        return self.repository.create_note(
            db,
            note_data
        )


    def get_all_notes(
            self,
            db
    ):

        return self.repository.get_all_notes(
            db
        )


    def get_note_by_id(
            self,
            db,
            note_id
    ):

        return self.repository.get_note_by_id(
            db,
            note_id
        )


    def update_note(
            self,
            db,
            note_id,
            note_data
    ):

        return self.repository.update_note(
            db,
            note_id,
            note_data
        )


    def delete_note(
            self,
            db,
            note_id
    ):

        return self.repository.delete_note(
            db,
            note_id
        )