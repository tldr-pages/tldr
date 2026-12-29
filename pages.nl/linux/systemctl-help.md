# systemctl help

> Toon de handleidingen van een of meer eenheden, of van de eenheid waartoe een proces behoort (via PID).
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#help%20PATTERN%E2%80%A6%7CPID%E2%80%A6>.

- Toon de handleiding van een specifieke eenheid:

`systemctl help {{eenheid}}`

- Toon de handleidingen van meerdere eenheden:

`systemctl help {{eenheid1 eenheid2 ...}}`

- Toon de handleiding van een gebruikerseenheid:

`systemctl help {{eenheid}} --user`

- Toon de handleiding zonder pager (alles tegelijk):

`systemctl help {{eenheid}} --no-pager`

- Toon de handleiding van de eenheid van een proces via PID:

`systemctl help {{proces_id}}`
