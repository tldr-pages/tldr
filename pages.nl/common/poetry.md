# poetry

> Beheer Python-pakketten en -afhankelijkheden.
> Sommige subcommando's zoals `about`, `check`, `env`, enz. hebben hun eigen documentatie.
> Zie ook: `asdf`, `pipenv`, `hatch`.
> Meer informatie: <https://python-poetry.org/docs/cli/>.

- Maak een nieuw Poetry-project aan in de map met een specifieke naam:

`poetry new {{projectnaam}}`

- Installeer en voeg een afhankelijkheid en zijn subafhankelijkheden toe aan het bestand `pyproject.toml` in de huidige map:

`poetry add {{afhankelijkheid}}`

- Installeer de afhankelijkheden van het project met het bestand `pyproject.toml` in de huidige map:

`poetry install`

- Initialiseer de huidige map interactief (voeg `-n` toe voor niet-interactief) als een nieuw Poetry-project:

`poetry init`

- Haal de nieuwste versie van alle afhankelijkheden op en werk `poetry.lock` bij:

`poetry update`

- Voer een commando uit in de virtuele omgeving van het project:

`poetry run {{commando}}`

- Verhoog de versie van het project in `pyproject.toml`:

`poetry version {{patch|minor|major|prepatch|preminor|premajor|prerelease}}`

- Start een shell binnen de virtuele omgeving van het project (gebruik `poetry shell` voor versies lager dan 2.0):

`eval "$(poetry env activate)"`
