# poetry-self

> Beheer de Poetry-installatie/runtime-omgeving zelf.
> Deze commando's verwijzen naar de bestanden `pyproject.toml` en `poetry.lock` in je Poetry-configuratiemap.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#self>.

- Installeer een pakket:

`poetry self add {{pakketnaam}}`

- Installeer afhankelijkheden uit het bestand `pyproject.toml` van de Poetry-installatie:

`poetry self install`

- Vergrendel afhankelijkheden uit het bestand `pyproject.toml` van de Poetry-installatie:

`poetry self lock`

- Verwijder een pakket:

`poetry self remove {{pakketnaam}}`

- Toon alle geïnstalleerde pakketten:

`poetry self show`

- Toon alle geïnstalleerde plugins:

`poetry self show plugins`

- Synchroniseer de runtime-omgeving met het bestand `poetry.lock` van de Poetry-installatie:

`poetry self sync`

- Werk afhankelijkheden bij uit het bestand `pyproject.toml` van de Poetry-installatie:

`poetry self update`
