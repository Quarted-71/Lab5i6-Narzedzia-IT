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
