from datetime import datetime

ARTISTS: list[dict] = [
    {
        "id": 1,
        "name": "Jimi Hendrix",
        "genre": "rock",
        "birth_date": datetime(1942, 11, 27),
        "is_active": False,
    },
    {
        "id": 2,
        "name": "Nirvana",
        "genre": "rock",
        "birth_date": datetime(1967, 2, 20),
        "is_active": False,
    },
    {
        "id": 3,
        "name": "Amy Winehouse",
        "genre": "jazz",
        "birth_date": datetime(1983, 9, 14),
        "is_active": False,
    },
    {
        "id": 4,
        "name": "The Weeknd",
        "genre": "pop",
        "birth_date": datetime(1990, 2, 16),
        "is_active": True,
    },
    {
        "id": 5,
        "name": "Bad Omens",
        "genre": "rock",
        "birth_date": None,
        "is_active": True,
    },
    {
        "id": 6,
        "name": "Herbie Hancock",
        "genre": "jazz",
        "birth_date": datetime(1940, 4, 12),
        "is_active": True,
    },
]
