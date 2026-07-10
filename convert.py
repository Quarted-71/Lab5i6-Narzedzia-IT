import argparse
import sys
from pathlib import Path

from converter.errors import ConversionError
from converter.formats import json_format, xml_format, yaml_format

SUPPORTED = {
    ".json": (json_format.load, json_format.save),
    ".yml": (yaml_format.load, yaml_format.save),
    ".yaml": (yaml_format.load, yaml_format.save),
    ".xml": (xml_format.load, xml_format.save),
}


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
    if ext not in SUPPORTED:
        raise ConversionError(
            f"Nieobsługiwany format pliku '{path}' ({ext or 'brak rozszerzenia'}). "
            f"Obsługiwane formaty: {', '.join(sorted(SUPPORTED))}"
        )
    return ext


def convert(source, destination):
    src_ext = get_format(source)
    dst_ext = get_format(destination)

    source_path = Path(source)
    if not source_path.exists():
        raise ConversionError(f"Plik źródłowy nie istnieje: {source}")
    if not source_path.is_file():
        raise ConversionError(f"Ścieżka źródłowa nie jest plikiem: {source}")

    load_fn, _ = SUPPORTED[src_ext]
    _, save_fn = SUPPORTED[dst_ext]

    data = load_fn(source)
    save_fn(data, destination)
    return data


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")

    args = parse_args(argv)
    try:
        convert(args.source, args.destination)
    except ConversionError as e:
        print(f"Błąd: {e}", file=sys.stderr)
        return 1
    except Exception as e:  # zabezpieczenie przed nieprzewidzianymi błędami
        print(f"Nieoczekiwany błąd: {e}", file=sys.stderr)
        return 1
    print(f"Przekonwertowano '{args.source}' -> '{args.destination}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
