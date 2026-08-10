import json
import os

DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "countries.json"
)


def get_country_profile(country: str):

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        countries = json.load(file)

    return countries.get(country, {})