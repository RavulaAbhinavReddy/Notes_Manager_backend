from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.database import Base, engine
import app.models.user
from app.middleware.logging import log_requests

import app.models.note
from app.utils.exception_handler import (
    note_not_found_handler,
    user_not_found_handler
)

from app.utils.custom_exception import (
    NoteNotFoundException,
    UserNotFoundException
)

app = FastAPI()

app.middleware(
    "http"
)(
    log_requests
)

Base.metadata.create_all(bind=engine)

app.include_router(
    api_router,
    prefix="/api/v1"
)

@app.get("/")
def home():
    return {"message": "Notes Manager API"}

app.add_exception_handler(
    NoteNotFoundException,
    note_not_found_handler
)

app.add_exception_handler(
    UserNotFoundException,
    user_not_found_handler
)