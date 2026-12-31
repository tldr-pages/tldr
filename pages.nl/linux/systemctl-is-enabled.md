# systemctl is-enabled

> Controleer of eenheidsbestanden zijn ingeschakeld.
> Zie ook: `systemctl enable`, `systemctl disable`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#is-enabled%20UNIT%E2%80%A6>.

- Toon de inschakelstatus:

`systemctl is-enabled {{eenheid1 eenheid2 ...}}`

- Onderdruk de uitvoer en geef alleen de afsluitcode terug:

`systemctl is-enabled {{eenheid}} {{[-q|--quiet]}}`

- Toon installatietargets en symlinkpaden:

`systemctl is-enabled {{eenheid}} {{[-l|--full]}}`
