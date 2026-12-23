# systemctl freeze

> Bevries een of meer eenheden.
> Bevroren eenheden kunnen worden hervat met `systemctl thaw`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#freeze%20PATTERN%E2%80%A6>.

- Bevries een specifieke eenheid:

`systemctl freeze {{eenheid}}`

- Bevries meerdere eenheden:

`systemctl freeze {{eenheid1 eenheid2 ...}}`

- Bevries alle draaiende eenheden:

`systemctl freeze '*'`
