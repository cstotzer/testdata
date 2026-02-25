from sqlmodel import select

from testdata import sqlalchemy, sqlmodel


def test_sqlalchemy_models() -> None:
    """Test that SQLAlchemy model s can be instantiated with test data."""
    session = sqlalchemy.session()
    artists = session.query(sqlalchemy.Artist).all()
    assert len(artists) == 6


def test_sqlmodel_models() -> None:
    """Test that SQLModel models can be instantiated with test data."""
    session = sqlmodel.session()
    artists = session.exec(select(sqlmodel.Artist)).all()
    assert len(artists) == 6
