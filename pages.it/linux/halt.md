# halt

> Arresta il sistema.
> Maggiori informazioni: <https://manned.org/halt>.

- Arresta il sistema:

`halt`

- Spegni il sistema (come `poweroff`):

`halt {{[-p|--poweroff]}}`

- Riavvia il sistema (come `reboot`):

`halt --reboot`

- Arresta immediatamente senza contattare il gestore di sistema:

`halt {{[-f|--force]}}`

- Scrivi la voce di spegnimento in wtmp senza arrestare il sistema:

`halt {{[-w|--wtmp-only]}}`
