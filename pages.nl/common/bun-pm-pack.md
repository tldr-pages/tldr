# bun pm pack

> Maak een `.tgz`-archief met de bestanden die naar npm zouden worden gepubliceerd (zelfde gedrag als `npm pack`).
> Meer informatie: <https://bun.com/docs/pm/cli/pm#pack>.

- Maak een tarball van de huidige workspace:

`bun pm pack`

- Simuleer het inpakken: voer alle stappen uit zonder de tarball naar schijf te schrijven:

`bun pm pack --dry-run`

- Sla de tarball op in een specifieke map:

`bun pm pack --destination {{pad/naar/map}}`

- Stel een exacte bestandsnaam voor de tarball in:

`bun pm pack --filename {{bestandsnaam}}`

- Sla de scripts prepack, postpack en prepare over:

`bun pm pack --ignore-scripts`

- Stel het `gzip`-compressieniveau in (0-9, standaard: 9):

`bun pm pack --gzip-level {{5}}`

- Toon alleen de bestandsnaam van de tarball en onderdruk uitgebreide logs:

`bun pm pack --quiet`
