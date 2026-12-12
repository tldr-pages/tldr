# poetry show

> Toon details van pakketten in je Poetry-project.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#show>.

- Toon alle pakketten:

`poetry show`

- Toon details van een specifiek pakket:

`poetry show {{pakketnaam}}`

- Toon details als afhankelijkheidsboom:

`poetry show {{[-t|--tree]}}`

- Toon alleen pakketten op het hoogste niveau (die expliciet in `pyproject.toml` zijn gedefinieerd):

`poetry show {{[-T|--top-level]}}`

- Toon verouderde pakketten:

`poetry show {{[-o|--outdated]}}`

- Toon de nieuwste versies van alle pakketten:

`poetry show {{[-l|--latest]}}`

- Sluit een of meer specifieke afhankelijkheidsgroepen uit:

`poetry show --without {{groep1,groep2,...}}`

- Toon alleen een of meer specifieke afhankelijkheidsgroepen:

`poetry show --only {{groep1,groep2,...}}`
