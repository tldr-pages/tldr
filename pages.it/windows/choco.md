# choco

> Il gestore di pacchetti Chocolatey.
> Alcuni sottocomandi come `install`, `upgrade`, `pin`, ecc. hanno la propria documentazione.
> Maggiori informazioni: <https://docs.chocolatey.org/en-us/choco/commands/>.

- Installa un pacchetto:

`choco install {{nome_pacchetto}}`

- Aggiorna uno specifico pacchetto installato:

`choco upgrade {{nome_pacchetto}}`

- Aggiorna tutti i pacchetti obsoleti confermando automaticamente tutte le richieste:

`choco upgrade all {{[-y|--yes]}}`

- Disinstalla un pacchetto confermando automaticamente tutte le richieste:

`choco uninstall {{nome_pacchetto}} {{[-y|--yes]}}`

- Cerca pacchetti per nome o parola chiave:

`choco search {{ricerca}}`

- Elenca tutti i pacchetti installati sulla macchina:

`choco list`

- Mostra i pacchetti per cui sono disponibili versioni più recenti:

`choco outdated`

- Installa un pacchetto da una specifica sorgente:

`choco install {{nome_pacchetto}} {{[-s|--source]}} {{sorgente}}`
