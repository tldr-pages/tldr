# winget

> Gestore di pacchetti di Windows.
> Maggiori informazioni: <https://learn.microsoft.com/windows/package-manager/winget>.

- Installa un pacchetto (usa `--source` quando il pacchetto è disponibile da più sorgenti):

`winget {{[add|install]}} {{pacchetto}}`

- Rimuovi un pacchetto (nota: `remove` può essere usato al posto di `uninstall`):

`winget {{[rm|uninstall]}} {{pacchetto}}`

- Mostra informazioni su un pacchetto:

`winget show {{pacchetto}}`

- Cerca un pacchetto:

`winget search {{pacchetto}}`

- Aggiorna tutti i pacchetti alle ultime versioni:

`winget upgrade {{[-r|--all]}}`

- Elenca tutti i pacchetti installati che possono essere gestiti con `winget`:

`winget {{[ls|list]}} {{[-s|--source]}} winget`

- Importa pacchetti da un file, o esporta i pacchetti installati in un file:

`winget {{import|export}} {{--import-file|--output}} {{percorso\del\file}}`

- Verifica i manifest prima di inviare una PR al repository winget-pkgs:

`winget validate {{percorso\del\manifest}}`
