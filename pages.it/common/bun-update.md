# bun update

> Aggiorna le dipendenze in un progetto Bun.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/update>.

- Aggiorna tutte le dipendenze:

`bun update`

- Aggiorna all'ultima versione, indipendentemente dalla sua compatibilità:

`bun update --latest`

- Aggiorna una specifica dipendenza:

`bun update {{nome_pacchetto}}`

- Aggiorna una dipendenza a una versione specifica:

`bun update {{nome_pacchetto}}@{{versione}}`

- Aggiorna i pacchetti in modo interattivo:

`bun update {{[-i|--interactive]}}`

- Aggiorna le dipendenze in modo ricorsivo in tutti i workspace:

`bun update {{[-r|--recursive]}}`

- Aggiorna le dipendenze in modo interattivo e ricorsivo:

`bun update {{[-i|--interactive]}} {{[-r|--recursive]}}`
