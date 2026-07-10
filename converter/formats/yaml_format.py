import yaml

from ..errors import ConversionError


def load(path):
    """Wczytuje plik .yml/.yaml do obiektu Pythona (dict/list) i weryfikuje jego składnię."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        raise ConversionError(f"Plik nie istnieje: {path}")
    except yaml.YAMLError as e:
        raise ConversionError(f"Błędna składnia YAML w pliku '{path}': {e}")
    except OSError as e:
        raise ConversionError(f"Nie można odczytać pliku '{path}': {e}")


def save(obj, path):
    """Zapisuje obiekt Pythona do pliku w formacie .yml/.yaml."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(obj, f, allow_unicode=True, sort_keys=False)
    except yaml.YAMLError as e:
        raise ConversionError(f"Danych nie można zapisać jako YAML: {e}")
    except OSError as e:
        raise ConversionError(f"Nie można zapisać pliku '{path}': {e}")
