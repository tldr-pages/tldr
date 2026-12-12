# bun run

> Esegui un file JavaScript/TypeScript o uno script da `package.json`.
> Maggiori informazioni: <https://bun.com/docs/runtime>.

- Esegui uno script definito in `package.json`:

`bun run {{nome_script}}`

- Esegui direttamente un file JavaScript o TypeScript:

`bun run {{percorso/del/file.ts}}`

- Esegui un file in modalità "watch" (si riavvia automaticamente quando il file cambia):

`bun run --watch {{percorso/del/file.ts}}`

- Esegui un file usando uno specifico file di configurazione:

`bun run {{[-c|--config]}} {{percorso/del/bunfig.toml}} {{percorso/del/file.ts}}`
