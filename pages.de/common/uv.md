# uv

> Ein schneller Python-Paket- und Projektmanager.
> Einige Unterbefehle wie `tool`, `python` usw. haben ihre eigene Nutzungsdokumentation.
> Weitere Informationen: <https://docs.astral.sh/uv/reference/cli/>.

- Erstelle ein neues Python-Projekt im aktuellen Verzeichnis:

`uv init`

- Erstelle ein neues Python-Projekt im angegebenen Pfad:

`uv init {{pfad/zum/verzeichnis}}`

- Füge dem Projekt eine neue Abhängigkeit hinzu:

`uv add {{paket}}`

- Entferne eine Abhängigkeit aus dem Projekt:

`uv remove {{paket}}`

- Führe ein Skript oder einen Befehl in der Projektumgebung aus:

`uv run {{pfad/zum/skript.py|befehl}}`

- Aktualisiere die Projektumgebung anhand von `pyproject.toml`:

`uv sync`

- Erstelle eine Lock-Datei für die Projektabhängigkeiten:

`uv lock`

- Baue das Projekt in Quell- und Binärdistributionen:

`uv build`
