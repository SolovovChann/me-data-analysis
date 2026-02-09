import argparse
import csv
import sys
from typing import IO, Iterator, cast

from reports import Entry


def main() -> int: ...


def _create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--files",
        type=argparse.FileType("r", encoding="utf-8"),
        nargs="+",
    )
    parser.add_argument("--report")

    return parser


def _read_files_as_entries(files: list[IO[str]]) -> Iterator[Entry]:
    for file in files:
        reader = csv.DictReader(file, strict=True)

        for row in reader:
            yield cast(Entry, row)

        file.close()


if __name__ == "__main__":
    sys.exit(main())
