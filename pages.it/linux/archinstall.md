# archinstall

> Installer guidato di Arch Linux.
> Maggiori informazioni: <https://archinstall.archlinux.page/installing/guided.html>.

- Avvia l'installer interattivo:

`archinstall`

- Simula un'installazione, seguendo l'installer interattivo e generando un file di configurazione senza installare nulla:

`archinstall --dry-run`

- Abilita le opzioni avanzate:

`archinstall --advanced`

- Installa usando i file di configurazione specificati:

`archinstall --config {{percorso/del/config.json}} --creds {{percorso/del/credentials.json}}`

- Installa usando file di configurazione da un server remoto:

`archinstall --config-url {{https://example.com/config.json}} --creds-url {{https://example.com/credentials.json}}`

- Installa usando lo script specificato:

`archinstall --script {{minimal|only_hd}}`
