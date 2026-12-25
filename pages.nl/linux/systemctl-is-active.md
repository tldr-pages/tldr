# systemctl is-active

> Controleer of een of meer systemd-eenheden actief zijn.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#is-active%20PATTERN%E2%80%A6>.

- Controleer of een eenheid actief is:

`systemctl is-active {{eenheid}}`

- Controleer of meerdere eenheden actief zijn:

`systemctl is-active {{eenheid1 eenheid2 ...}}`

- Controleer of een eenheid actief is zonder de status naar `stdout` te schrijven:

`systemctl is-active {{eenheid}} {{[-q|--quiet]}}`

- Controleer of een gebruikerseenheid actief is:

`systemctl is-active {{eenheid}} --user`
