# systemctl status

> Toon de status van systemd-eenheden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#status%20PATTERN%E2%80%A6%7CPID%E2%80%A6%5D>.

- Toon de status van een systemd-eenheid:

`systemctl status {{eenheid}}.{{service|timer|socket|target|...}}`

- Toon de status van mislukte eenheden:

`systemctl status --failed`

- Toon alle draaiende services:

`systemctl status`

- Toon alle eenheden in het systeem:

`systemctl status {{[-a|--all]}}`

- Toon alle eenheden van een specifiek type:

`systemctl status {{[-t|--type]}} {{service|timer|socket|target|...}}`

- Toon alle eenheden met een specifieke status:

`systemctl status --state {{active|inactive|failed}}`

- Toon de status van een gebruikerseenheid:

`systemctl status {{eenheid}} --user`
