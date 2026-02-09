from itertools import groupby
from typing import Iterable, TypedDict


class Entry(TypedDict):
    country: str
    year: str
    gdp: str
    gdp_growth: str
    inflation: str
    unemployment: str
    population: str
    continent: str


def cast_to_int(value: str, *, default: int = 0) -> int:
    if not value:
        return default

    try:
        return int(value.strip().replace(",", ""))
    except ValueError:
        return default


def group_entries_by_country(entries: Iterable[Entry]):
    return groupby(
        sorted(entries, key=lambda report: report["country"]),
        key=lambda report: report["country"],
    )
