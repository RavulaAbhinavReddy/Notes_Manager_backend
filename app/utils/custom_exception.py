class NoteNotFoundException(Exception):

    def __init__(self):

        self.message = "Note not found"


class UserNotFoundException(Exception):

    def __init__(self):

        self.message = "User not found"