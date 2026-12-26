# poetry build

> Bouw een Poetry-pakket als tarball en wheel.
> Meer informatie: <https://python-poetry.org/docs/cli/#build>.

- Bouw een tarball en een wheel voor het project:

`poetry build`

- Bouw een wheel-pakket:

`poetry build {{[-f|--format]}} wheel`

- Bouw een broncodedistributie (sdist):

`poetry build {{[-f|--format]}} sdist`

- Maak de uitvoermap schoon voordat er wordt gebouwd:

`poetry build --clean`

- Stel de uitvoermap in:

`poetry build {{[-o|--output]}} {{pad/naar/map}}`
