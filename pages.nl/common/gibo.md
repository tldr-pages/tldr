# gibo

> Haal gitignore-sjablonen op.
> Meer informatie: <https://github.com/simonwhitaker/gibo>.

- Toon beschikbare sjablonen:

`gibo list`

- Schrijf een sjabloon naar `stdout`:

`gibo dump {{sjabloon}}`

- Schrijf een sjabloon naar `.gitignore`:

`gibo dump {{sjabloon}} >>{{.gitignore}}`

- Zoek naar sjablonen die een bepaalde string bevatten:

`gibo search {{zoekstring}}`

- Werk de beschikbare lokale sjablonen bij:

`gibo update`
