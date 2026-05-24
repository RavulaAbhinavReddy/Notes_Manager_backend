from fastapi import Request
from fastapi.responses import JSONResponse

from app.utils.custom_exception import (
    NoteNotFoundException,
    UserNotFoundException
)


async def note_not_found_handler(
        request: Request,
        exc: NoteNotFoundException
):

    return JSONResponse(
        status_code=404,
        content={
            "message": exc.message
        }
    )


async def user_not_found_handler(
        request: Request,
        exc: UserNotFoundException
):

    return JSONResponse(
        status_code=404,
        content={
            "message": exc.message
        }
    )