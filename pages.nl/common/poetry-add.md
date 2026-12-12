# poetry add

> Voeg vereiste pakketten toe aan het bestand `pyproject.toml` in Poetry.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#add>.

- Voeg vereiste pakketten toe:

`poetry add {{pakketnaam}}`

- Voeg vereiste pakketten toe aan een specifieke groep afhankelijkheden:

`poetry add {{pakketnaam}} --group {{groepsnaam}}`

- Voeg een specifieke versie van een pakket toe:

`poetry add {{pakketnaam}}=={{versie}}`

- Voeg een specifieke versie van een pakket toe die gelijk is aan of ouder is dan een opgegeven versie:

`poetry add {{pakketnaam}}<={{versie}}`

- Voeg een specifieke versie van een pakket toe die gelijk is aan of nieuwer is dan een opgegeven versie:

`poetry add {{pakketnaam}}>={{versie}}`
