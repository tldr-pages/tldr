# poetry version

> Beheer de versie van een Poetry-project.
> Gaat uit van de volgende projectfasen: `patch`, `minor`, `major`, `prepatch`, `preminor`, `premajor`, `prerelease`.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#version>.

- Toon de huidige versie:

`poetry version {{[-s|--short]}}`

- Zet het project in een specifieke fase:

`poetry version {{fase}}`

- Verhoog het project naar de volgende prerelease-fase:

`poetry version --next-phase`

- Simuleer het ophogen van de versie naar een opgegeven fase zonder naar `pyproject.toml` te schrijven:

`poetry version {{fase}} --dry-run`
