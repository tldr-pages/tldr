# systemctl is-failed

> Controleer of een of meer systemd-eenheden zijn mislukt.
> Zie ook: `systemctl is-active`, `systemctl status`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#is-failed%20PATTERN%E2%80%A6>.

- Controleer of er mislukte eenheden zijn:

`systemctl is-failed`

- Controleer of een of meerdere eenheden zijn mislukt:

`systemctl is-failed {{eenheid1 eenheid2 ...}}`

- Onderdruk de uitvoer en geef alleen de afsluitcode terug:

`systemctl is-failed {{eenheid}} {{[-q|--quiet]}}`

- Controleer of een gebruikerseenheid is mislukt:

`systemctl is-failed {{eenheid}} --user`
