from itertools import groupby
from statistics import mean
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


class AverageGDPReport(TypedDict):
    country: str
    gdp: float


def cast_to_int(value: str, *, default: int = 0) -> int:
    if not value:
        return default

    try:
        return int(value.strip().replace(",", ""))
    except ValueError:
        return default


def calculate_average_gdp(reports: Iterable[Entry]) -> float:
    return round(
        mean(cast_to_int(report["gdp"]) for report in reports),
        ndigits=2,
    )


def group_entries_by_country(entries: Iterable[Entry]):
    return groupby(
        sorted(entries, key=lambda report: report["country"]),
        key=lambda report: report["country"],
    )


def make_average_gdp_report(
    entries: Iterable[Entry],
) -> list[AverageGDPReport]:
    entries_grouped_by_county = group_entries_by_country(entries)
    report: list[AverageGDPReport] = [
        {"country": name, "gdp": calculate_average_gdp(entries)}
        for name, entries in entries_grouped_by_county
    ]

    return sorted(report, key=lambda report: report["gdp"], reverse=True)
