import json
from pathlib import Path
from dataclasses import asdict

from app.models import Car, Rental


ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"

CARS_FILE = DATA_DIR / "cars.json"
RENTALS_FILE = DATA_DIR / "rentals.json"


def read_json(path):

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_cars():

    data = read_json(CARS_FILE)

    return [Car(**item) for item in data]


def load_rentals():

    data = read_json(RENTALS_FILE)

    return [Rental(**item) for item in data]


def save_cars(cars):

    DATA_DIR.mkdir(exist_ok=True)

    with CARS_FILE.open("w", encoding="utf-8") as file:

        json.dump(
            [asdict(car) for car in cars],
            file,
            ensure_ascii=False,
            indent=4
        )


def save_rentals(rentals):

    DATA_DIR.mkdir(exist_ok=True)

    with RENTALS_FILE.open("w", encoding="utf-8") as file:

        json.dump(
            [asdict(rental) for rental in rentals],
            file,
            ensure_ascii=False,
            indent=4
        )
        