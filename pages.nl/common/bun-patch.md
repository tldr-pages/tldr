# bun patch

> Bereid een pakket voor op patchen of genereer een patchbestand.
> Meer informatie: <https://bun.com/docs/pm/cli/patch>.

- Bereid een pakket voor op patchen:

`bun patch {{pakket}}`

- Bereid een specifieke versie van een pakket voor:

`bun patch {{pakket}}@{{versie}}`

- Bereid een pakket voor dat op een specifiek pad staat:

`bun patch {{pad/naar/pakket}}`

- Genereer een patchbestand voor wijzigingen aan een pakket:

`bun patch --commit {{pad/naar/pakket}}`

- Genereer een patchbestand en sla het op in een eigen map:

`bun patch --commit {{pad/naar/pakket}} --patches-dir {{pad/naar/map}}`
