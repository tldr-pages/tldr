# systemctl is-system-running

> Controleer de huidige status van het systeem.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#is-system-running>.

- Controleer of het systeem operationeel is en toon de huidige status:

`systemctl is-system-running`

- Controleer de huidige status stil (geen uitvoer, alleen afsluitstatus):

`systemctl is-system-running {{[-q|--quiet]}}`

- Wacht tot het opstartproces is voltooid voordat de huidige status wordt getoond:

`systemctl is-system-running --wait`
