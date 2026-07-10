import xmltodict
import xml.parsers.expat

from ..errors import ConversionError


def load(path):
    """Wczytuje plik .xml do obiektu Pythona (dict) i weryfikuje jego składnię."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        raise ConversionError(f"Plik nie istnieje: {path}")
    except OSError as e:
        raise ConversionError(f"Nie można odczytać pliku '{path}': {e}")

    try:
        return xmltodict.parse(content)
    except xml.parsers.expat.ExpatError as e:
        raise ConversionError(f"Błędna składnia XML w pliku '{path}': {e}")
