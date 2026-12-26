# systemctl list-automounts

> Toon automount-eenheden die momenteel in het geheugen staan, met mountpaden en eenheidsnamen.
> Zie ook: `systemctl list-units`, `systemctl list-unit-files`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-automounts%20PATTERN%E2%80%A6>.

- Toon automount-eenheden die momenteel in het geheugen staan:

`systemctl list-automounts`

- Toon alle automount-eenheden, inclusief inactieve:

`systemctl list-automounts {{[-a|--all]}}`

- Filter automount-eenheden op status:

`systemctl list-automounts --state {{active|inactive|failed|...}}`

- Filter automount-eenheden op naampatroon:

`systemctl list-automounts {{patroon1 patroon2 ...}}`
