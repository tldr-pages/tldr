# dolt

> Een SQL-database die je net als een Git-repository kunt forken, klonen, vertakken, samenvoegen, pushen en pullen.
> Sommige subcommando's zoals `commit` hebben hun eigen documentatie.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli>.

- Initialiseer een nieuwe Dolt-gegevensrepository:

`dolt init`

- Toon de status van de huidige werkboom:

`dolt status`

- Voeg een externe Dolt-repository toe:

`dolt remote add {{repository_naam}} {{url}}`

- Stage wijzigingen aan tabellen:

`dolt add {{tabelnaam}}`

- Leg gestagede wijzigingen vast in de repository:

`dolt commit {{[-m|--message]}} "{{commitbericht}}"`

- Push lokale wijzigingen naar een remote:

`dolt push`

- Pull wijzigingen van een remote:

`dolt pull`
