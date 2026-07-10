import json

from ..errors import ConversionError


def load(path):
    """Wczytuje plik .json do obiektu Pythona (dict/list) i weryfikuje jego składnię."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise ConversionError(f"Plik nie istnieje: {path}")
    except json.JSONDecodeError as e:
        raise ConversionError(f"Błędna składnia JSON w pliku '{path}': {e}")
    except OSError as e:
        raise ConversionError(f"Nie można odczytać pliku '{path}': {e}")


def save(obj, path):
    """Zapisuje obiekt Pythona do pliku w formacie .json."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
    except (TypeError, ValueError) as e:
        raise ConversionError(f"Danych nie można zapisać jako JSON: {e}")
    except OSError as e:
        raise ConversionError(f"Nie można zapisać pliku '{path}': {e}")
