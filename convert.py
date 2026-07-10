import argparse
import sys
from pathlib import Path

from converter.errors import ConversionError

SUPPORTED_EXTENSIONS = {".json", ".yml", ".yaml", ".xml"}


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="convert",
        description="Konwerter danych między formatami .json, .xml oraz .yml/.yaml",
    )
    parser.add_argument("source", help="Ścieżka do pliku źródłowego (.json/.xml/.yml/.yaml)")
    parser.add_argument("destination", help="Ścieżka do pliku docelowego (.json/.xml/.yml/.yaml)")
    return parser.parse_args(argv)


def get_format(path):
    ext = Path(path).suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ConversionError(
            f"Nieobsługiwany format pliku '{path}' ({ext or 'brak rozszerzenia'}). "
            f"Obsługiwane formaty: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )
    return ext


def main(argv=None):
    args = parse_args(argv)
    src_ext = get_format(args.source)
    dst_ext = get_format(args.destination)
    print(f"Źródło: {args.source} ({src_ext}), cel: {args.destination} ({dst_ext})")
    print("Właściwa konwersja danych zostanie dodana w kolejnych taskach (Task2-Task7).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
