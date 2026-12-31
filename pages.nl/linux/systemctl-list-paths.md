# systemctl list-paths

> Toon padeenheden die momenteel in het geheugen staan, gesorteerd op pad.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-paths%20PATTERN%E2%80%A6>.

- Toon alle padeenheden die momenteel in het geheugen staan:

`systemctl list-paths`

- Toon padeenheden die overeenkomen met een specifiek jokertekenpatroon, d.w.z. een `glob`:

`systemctl list-paths {{patroon}}`

- Toon padeenheden die overeenkomen met meerdere patronen:

`systemctl list-paths {{patroon_1 patroon_2 ...}}`

- Toon alle padeenheden, inclusief inactieve:

`systemctl list-paths {{[-a|--all]}}`

- Filter padeenheden op status:

`systemctl list-paths --state {{status}}`

- Toon ook eenheidstypen in de uitvoer:

`systemctl list-paths --show-types`
