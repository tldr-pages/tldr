# bun why

> Spiega perché un pacchetto è installato mostrando la sua catena di dipendenze.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/why>.

- Spiega perché uno specifico pacchetto è installato:

`bun why {{nome_pacchetto}}`

- Spiega perché sono installati tutti i pacchetti che corrispondono a un pattern:

`bun why "{{pattern}}"`

- Spiega perché sono installati i pacchetti di una specifica organizzazione:

`bun why "@{{organizzazione}}/*"`

- Mostra solo le dipendenze di primo livello:

`bun why {{nome_pacchetto}} --top`

- Limita la profondità dell'albero delle dipendenze:

`bun why {{nome_pacchetto}} --depth {{numero}}`
