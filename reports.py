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


def group_entries_by_country(entries: Iterable[Entry]):
    return groupby(
        sorted(entries, key=lambda report: report["country"]),
        key=lambda report: report["country"],
    )
