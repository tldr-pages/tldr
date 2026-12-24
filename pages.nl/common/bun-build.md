# bun build

> Bundel JavaScript- en TypeScript-bestanden met de snelle native bundler van Bun.
> Meer informatie: <https://bun.com/docs/bundler>.

- Bundel een entrypoint naar één uitvoerbestand:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}}`

- Bundel meerdere entrypoints naar een uitvoermap:

`bun build {{pad/naar/entry1.ts pad/naar/entry2.ts ...}} --outdir {{pad/naar/dist}}`

- Bundel met sourcemaps voor debuggen:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}} --sourcemap`

- Bundel met minificatie voor productie:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}} --minify`

- Bundel voor een specifieke doelomgeving:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}} --target {{browser|bun|node}}`

- Bundel naar een zelfstandig uitvoerbaar bestand:

`bun build {{pad/naar/entry.ts}} --compile --outfile {{pad/naar/uitvoerbaar_bestand}}`

- Volg bestandswijzigingen en bouw automatisch opnieuw:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}} --watch`

- Bundel met externe afhankelijkheden die niet in de uitvoer worden opgenomen:

`bun build {{pad/naar/entry.ts}} --outfile {{pad/naar/output.js}} {{[-e|--external]}} {{react react-dom}}`
