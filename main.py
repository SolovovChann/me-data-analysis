import argparse
import csv
import sys
from typing import IO, Any, Callable, Iterable, Iterator, cast

from reports import Entry, make_average_gdp_report


REPORT_MAPPING: dict[str, Callable[[Iterable[Entry]], Iterable[Any]]] = {
    "average-gdp": make_average_gdp_report,
}


def main() -> int: ...


def _create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--files",
        type=argparse.FileType("r", encoding="utf-8"),
        nargs="+",
    )
    parser.add_argument(
        "--report",
        choices=REPORT_MAPPING.keys(),
    )

    return parser


def _read_files_as_entries(files: list[IO[str]]) -> Iterator[Entry]:
    for file in files:
        reader = csv.DictReader(file, strict=True)

        for row in reader:
            yield cast(Entry, row)

        file.close()


if __name__ == "__main__":
    sys.exit(main())
