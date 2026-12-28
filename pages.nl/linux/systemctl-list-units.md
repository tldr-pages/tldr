# systemctl list-units

> Toon eenheden die systemd momenteel in het geheugen heeft.
> Zie ook: `systemctl list-unit-files`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-units%20PATTERN%E2%80%A6>.

- Toon eenheden die actief zijn, wachtende taken hebben of zijn mislukt:

`systemctl list-units`

- Toon alle eenheden, inclusief inactieve:

`systemctl list-units {{[-a|--all]}}`

- Filter op eenheidstype:

`systemctl list-units {{[-t|--type]}} {{service|socket|timer|...}}`

- Filter op status:

`systemctl list-units --state {{running|listening|dead|...}}`

- Filter op een naampatroon:

`systemctl list-units 'systemd*'`

- Schrijf de uitvoer direct naar `stdout`:

`systemctl list-units --no-pager`

- Toon de uitvoer zonder kop- of voetregels (voor scripts):

`systemctl list-units --no-legend`
