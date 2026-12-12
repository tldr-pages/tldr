# poetry new

> Maak een nieuw Poetry-project aan in een specifieke map.
> Meer informatie: <https://python-poetry.org/docs/cli/#new>.

- Maak een nieuw project aan (standaard met `src`-indeling):

`poetry new {{pad/naar/map}}`

- Maak een nieuw project aan en vraag interactief om configuratiedetails:

`poetry new {{pad/naar/map}} {{[-i|--interactive]}}`

- Maak een nieuw project aan met een specifieke pakketnaam:

`poetry new {{pad/naar/map}} --name {{pakketnaam}}`

- Maak een nieuw project aan met de platte indeling (zonder de map `src`):

`poetry new {{pad/naar/map}} --flat`

- Maak een nieuw project aan met een specifieke auteur:

`poetry new {{pad/naar/map}} --author "{{Naam <e-mail@voorbeeld.nl>}}"`

- Maak een nieuw project aan met een specifiek README-formaat:

`poetry new {{pad/naar/map}} --readme {{md|rst|txt|...}}`
