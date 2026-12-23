# systemctl list-unit-files

> Toon geïnstalleerde eenheidsbestanden en hun inschakelstatus.
> Zie ook: `systemctl list-units`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-unit-files%20PATTERN%E2%80%A6>.

- Toon geïnstalleerde eenheidsbestanden en hun status:

`systemctl list-unit-files`

- Filter op status:

`systemctl list-unit-files --state {{enabled|disabled|static|...}}`

- Filter op eenheidstype:

`systemctl list-unit-files {{[-t|--type]}} {{service|socket|timer|...}}`

- Filter op een naampatroon:

`systemctl list-unit-files '{{sshd*}}'`

- Schrijf de uitvoer direct naar `stdout`:

`systemctl list-unit-files --no-pager`

- Toon de uitvoer zonder kop- of voetregels:

`systemctl list-unit-files --no-legend`
