# bun remove

> Rimuovi una dipendenza da `package.json`.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/remove>.

- Rimuovi una dipendenza:

`bun {{[rm|remove]}} {{nome_pacchetto}}`

- Rimuovi più dipendenze:

`bun {{[rm|remove]}} {{nome_pacchetto1 nome_pacchetto2 ...}}`

- Rimuovi un pacchetto installato globalmente:

`bun {{[rm|remove]}} {{[-g|--global]}} {{nome_pacchetto}}`

- Rimuovi una dipendenza senza aggiornare il file `package.json`:

`bun {{[rm|remove]}} --no-save {{nome_pacchetto}}`

- Simula l'esecuzione del comando senza rimuovere davvero i pacchetti:

`bun {{[rm|remove]}} --dry-run {{nome_pacchetto}}`
