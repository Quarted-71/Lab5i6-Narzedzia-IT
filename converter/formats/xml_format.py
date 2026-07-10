import xmltodict
import xml.parsers.expat

from ..errors import ConversionError

ROOT_TAG = "root"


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


def save(obj, path):
    """Zapisuje obiekt Pythona do pliku w formacie .xml.

    XML wymaga dokładnie jednego elementu głównego, więc jeżeli obiekt
    nie jest słownikiem z jednym kluczem (np. lista lub wartość
    skalarna wczytana z .json/.yml), zostaje owinięty w sztuczny
    element <root>.
    """
    if not isinstance(obj, dict) or len(obj) != 1:
        obj = {ROOT_TAG: obj}

    try:
        xml_str = xmltodict.unparse(obj, pretty=True, indent="  ")
    except ValueError as e:
        raise ConversionError(
            f"Struktury danych nie można zapisać jako XML: {e}"
        )

    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(xml_str)
    except OSError as e:
        raise ConversionError(f"Nie można zapisać pliku '{path}': {e}")
