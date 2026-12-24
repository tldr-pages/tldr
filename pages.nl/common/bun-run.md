# bun run

> Voer een JavaScript-/TypeScript-bestand of een script uit `package.json` uit.
> Meer informatie: <https://bun.com/docs/runtime>.

- Voer een in `package.json` gedefinieerd script uit:

`bun run {{scriptnaam}}`

- Voer direct een JavaScript- of TypeScript-bestand uit:

`bun run {{pad/naar/bestand.ts}}`

- Voer een bestand uit in "watch"-modus (start automatisch opnieuw wanneer het bestand wijzigt):

`bun run --watch {{pad/naar/bestand.ts}}`

- Voer een bestand uit met een specifiek configuratiebestand:

`bun run {{[-c|--config]}} {{pad/naar/bunfig.toml}} {{pad/naar/bestand.ts}}`
