# systemctl thaw

> Ontdooi (hervat) een of meer bevroren eenheden.
> Eenheden kunnen worden bevroren met `systemctl freeze`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#thaw%20PATTERN%E2%80%A6>.

- Ontdooi een specifieke eenheid:

`systemctl thaw {{eenheid}}`

- Ontdooi meerdere eenheden:

`systemctl thaw {{eenheid1 eenheid2 ...}}`

- Ontdooi alle momenteel bevroren eenheden:

`systemctl thaw '*'`
