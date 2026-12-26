# apk

> Strumento di gestione dei pacchetti di Alpine Linux.
> Maggiori informazioni: <https://wiki.alpinelinux.org/wiki/Alpine_Package_Keeper>.

- Aggiorna gli indici dei repository e tutti i pacchetti:

`apk upgrade {{[-U|--update-cache]}}`

- Aggiorna solo gli indici dei repository:

`apk update`

- Installa un nuovo pacchetto:

`apk add {{pacchetto}}`

- Rimuovi un pacchetto:

`apk del {{pacchetto}}`

- Ripara/reinstalla un pacchetto senza modificare le dipendenze principali:

`apk fix {{pacchetto}}`

- Cerca pacchetti con una parola chiave nel nome ed elenca i risultati con le descrizioni:

`apk search {{[-v|--verbose]}} {{parola_chiave}}`

- Cerca pacchetti con una parola chiave nella descrizione:

`apk search {{[-d|--description]}} {{parola_chiave}}`

- Mostra informazioni su uno specifico pacchetto:

`apk info {{pacchetto}}`
