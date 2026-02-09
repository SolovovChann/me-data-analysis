import argparse
import csv
import sys
from typing import IO, Any, Callable, Iterable, Iterator, cast

import tabulate

from reports import Entry, make_average_gdp_report


REPORT_MAPPING: dict[str, Callable[[Iterable[Entry]], Iterable[Any]]] = {
    "average-gdp": make_average_gdp_report,
}


def main() -> int:
    parser = _create_parser()
    args = parser.parse_args()

    if not args.files:
        print("Specify at least one file with a '--file' flag")
        return 1

    if not args.report:
        print("Specify report type with a '--report' flag")
        return 1

    entries = _read_files_as_entries(args.files)
    report = REPORT_MAPPING[args.report](entries)

    print(
        tabulate.tabulate(
            report,
            headers="keys",
            tablefmt="pretty",
            showindex=True,
        )
    )

    return 0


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
