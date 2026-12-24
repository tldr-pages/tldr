# hatch

> Moderne, uitbreidbare beheerder voor Python-projecten.
> Zie ook: `poetry`.
> Meer informatie: <https://hatch.pypa.io/latest/cli/reference/>.

- Maak een nieuw Hatch-project aan:

`hatch new {{projectnaam}}`

- Initialiseer Hatch voor een bestaand project:

`hatch new --init`

- Bouw een Hatch-project:

`hatch build`

- Verwijder buildartefacten:

`hatch clean`

- Maak een standaardomgeving aan met afhankelijkheden die in het bestand `pyproject.toml` zijn gedefinieerd:

`hatch env create`

- Toon omgevingsafhankelijkheden als tabel:

`hatch dep show table`
