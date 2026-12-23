# systemctl preset

> Zet de inschakelstatus van eenheidsbestanden terug naar de standaardwaarden uit de preset-beleidsbestanden.
> Zie ook: `systemctl preset-all`, `systemctl list-unit-files`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#preset%20UNIT%E2%80%A6>.

- Zet de inschakelstatus terug naar de preset-standaardwaarden:

`systemctl preset {{eenheid1 eenheid2 ...}}`

- Schakel alleen in als dit in het preset-beleid als ingeschakeld is gemarkeerd:

`systemctl preset {{eenheid}} --preset-mode enable-only`

- Schakel alleen uit als dit in het preset-beleid als uitgeschakeld is gemarkeerd:

`systemctl preset {{eenheid}} --preset-mode disable-only`

- Onderdruk de uitvoer en geef alleen de afsluitcode terug:

`systemctl preset {{eenheid}} {{[-q|--quiet]}}`
