# poetry init

> Maak interactief een eenvoudig `pyproject.toml`-bestand aan.
> Meer informatie: <https://python-poetry.org/docs/cli/#init>.

- Maak interactief een `pyproject.toml`-bestand aan:

`poetry init`

- Maak een `pyproject.toml`-bestand aan met vooraf ingevulde waarden:

`poetry init --name {{pakketnaam}} --author "{{auteursnaam <e-mail@voorbeeld.nl>}}"`

- Maak een `pyproject.toml`-bestand aan zonder interactie (met standaardwaarden):

`poetry init {{[-n|--no-interaction]}}`

- Maak een `pyproject.toml`-bestand aan en voeg een afhankelijkheid toe:

`poetry init --dependency {{pakketnaam}}`

- Maak een `pyproject.toml`-bestand aan en voeg een ontwikkelafhankelijkheid toe:

`poetry init --dev-dependency {{pakketnaam}}`

- Toon de help:

`poetry init {{[-h|--help]}}`
