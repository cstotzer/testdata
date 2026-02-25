from __future__ import annotations

from datetime import datetime  # noqa: TC003

from sqlalchemy import (
    NVARCHAR,
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    create_engine,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    mapped_column,
    relationship,
)

from testdata.albums import ALBUMS
from testdata.artists import ARTISTS
from testdata.core import Genre, load_artists


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""


class Artist(Base):
    """SQLAlchemy artist model."""

    __tablename__ = "artists"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(NVARCHAR(120))
    genre: Mapped[Genre] = mapped_column(default=Genre.OTHER)
    birth_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    albums: Mapped[list[Album]] = relationship(
        "Album", back_populates="artist", cascade="all, delete-orphan"
    )


class Album(Base):
    """SQLAlchemy album model."""

    __tablename__ = "albums"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(NVARCHAR(160), nullable=False)
    artist_id: Mapped[int] = mapped_column(
        ForeignKey("artists.id"), nullable=False
    )

    artist: Mapped[Artist] = relationship("Artist", back_populates="albums")
    # New fields
    release_date: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )
    rating: Mapped[int | None] = mapped_column(
        Integer, default=3, nullable=True
    )


def session(url: str = "sqlite:///:memory:") -> Session:
    """Fixture for creating a SQLAlchemy session with in-memory SQLite database.

    Returns:
        A SQLAlchemy session with an in-memory SQLite database.
    """
    engine = create_engine(url, echo=True)

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        for artist in ARTISTS:
            session.add(Artist(**artist))
        for album in ALBUMS:
            session.add(Album(**album))
        session.commit()
        return session
