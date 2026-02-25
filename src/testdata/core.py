import json
from datetime import datetime
from enum import StrEnum
from pathlib import Path
from typing import Any


class Genre(StrEnum):
    """Music genre enumeration."""

    POP = "pop"
    ROCK = "rock"
    METAL = "metal"
    JAZZ = "jazz"
    CLASSICAL = "classical"
    OTHER = "other"


RESOURCES = Path(__file__).parent.parent / "resources"


class _DateTimeDecoder(json.JSONDecoder):
    """JSON decoder that converts fields ending with '_date' to datetime objects."""

    def __init__(self, *args: tuple[Any], **kwargs) -> None:  # noqa: ANN003
        super().__init__(object_hook=self._object_hook, **kwargs)

    @staticmethod
    def _object_hook(obj: dict[str, Any]) -> dict[str, Any]:
        for field, value in obj.items():
            if field.endswith("_date") and value is not None:
                obj[field] = datetime.fromisoformat(value)
        return obj


def load_artists() -> list[dict]:
    """Load and deserialize artist test data from JSON files.

    Returns:
        List of artist dictionaries.
    """
    with Path(RESOURCES / "artists.json").open(encoding="utf-8") as f:
        return json.load(f, cls=_DateTimeDecoder)


def load_albums() -> list[dict]:
    """Load and deserialize album test data from JSON files.

    Returns:
        List of album dictionaries.
    """
    with Path(RESOURCES / "albums.json").open(encoding="utf-8") as f:
        return json.load(f, cls=_DateTimeDecoder)
