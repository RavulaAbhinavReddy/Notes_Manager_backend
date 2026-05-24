from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean
)

from app.core.database import Base


class Note(Base):

    __tablename__ = "notes"

    __table_args__ = {
        "extend_existing": True
    }

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(50)
    )

    content = Column(
        String(500)
    )

    important = Column(
        Boolean,
        default=False
    )

    rating = Column(
        Integer
    )

    tags = Column(
        String(200)
    )

    author_name = Column(
        String(50)
    )

    author_email = Column(
        String(100)
    )

    category = Column(
        String(50),
        nullable=True
    )