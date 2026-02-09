import argparse
import sys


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


if __name__ == "__main__":
    sys.exit(main())
