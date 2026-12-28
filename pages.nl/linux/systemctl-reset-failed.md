# systemctl reset-failed

> Zet de status "failed" van een of meer eenheden terug.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#reset-failed%20%5BPATTERN%E2%80%A6%5D>.

- Zet de mislukt-status van alle eenheden terug:

`systemctl reset-failed`

- Zet de mislukt-status van een specifieke eenheid terug:

`systemctl reset-failed {{eenheid}}`

- Zet meerdere eenheden tegelijk terug:

`systemctl reset-failed {{eenheid_1 eenheid_2 ...}}`
