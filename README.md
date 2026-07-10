# Konwerter JSON / XML / YAML

Projekt zaliczeniowy Lab5i6 — Narzędzia w branży IT.

Program konsolowy oraz aplikacja z prostym UI (PyQt5) do konwersji danych
pomiędzy formatami `.json`, `.xml` i `.yml`/`.yaml`. Dane wczytywane są do
wspólnego obiektu Pythona (`dict`/`list`), dzięki czemu można konwertować
między dowolną parą obsługiwanych formatów.

## Instalacja zależności

```powershell
.\installResources.ps1
```

## Użycie (CLI)

```
py convert.py pathFile1.x pathFile2.y
```

np.

```
py convert.py samples\example.json samples\example.yaml
```

## Użycie (UI)

```
py ui.py
```

## Budowanie pliku .exe

```
pyinstaller --onefile convert.py
pyinstaller --onefile --noconsole ui.py
```

## Struktura projektu

- `convert.py` — punkt wejścia CLI, parsowanie argumentów (Task1)
- `converter/formats/json_format.py` — wczytywanie/zapis .json (Task2, Task3)
- `converter/formats/yaml_format.py` — wczytywanie/zapis .yml (Task4, Task5)
- `converter/formats/xml_format.py` — wczytywanie/zapis .xml (Task6, Task7)
- `ui.py` — interfejs graficzny PyQt5, konwersja w osobnym wątku (Task8, Task9)
- `installResources.ps1` — lista komend `pip install` używanych w projekcie (Task0)
- `.github/workflows/build-exe.yml` — automatyczne budowanie `.exe` (GitHub Actions)
- `samples/` — przykładowe pliki do testów ręcznych

## GitHub Actions

Workflow buduje `convert.exe` na `windows-latest`, uruchamiany:
- automatycznie co tydzień (harmonogram `cron`),
- automatycznie po pushu na `main`,
- ręcznie (`workflow_dispatch`).

Zbudowany plik `.exe` jest publikowany jako artefakt (`actions/upload-artifact`).
