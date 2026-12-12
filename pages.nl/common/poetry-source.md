# poetry source

> Voeg bronconfiguraties toe aan je Poetry-project.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#source>.

- Voeg een bronconfiguratie toe:

`poetry source add {{bronnaam}} {{bron_url}}`

- Stel de prioriteit van een bron in:

`poetry source add --priority {{primary|supplemental|explicit}} {{bronnaam}} {{bron_url}}`

- Toon informatie over alle bronnen:

`poetry source show`

- Toon informatie over een specifieke bron:

`poetry source show {{bronnaam}}`

- Verwijder een bron uit je `pyproject.toml`-bestand:

`poetry source remove {{bronnaam}}`
