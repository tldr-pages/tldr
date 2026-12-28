# systemctl bind

> Koppel tijdelijk een bestand of map van de host via een bind-mount in de mount-namespace van een eenheid.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#bind%20UNIT%20PATH%20%5BPATH%5D>.

- Koppel een hostpad via een bind-mount op dezelfde locatie in de eenheid:

`systemctl bind {{eenheid}} /{{pad/naar/host_map}}`

- Koppel een hostpad via een bind-mount op een andere locatie in de eenheid:

`systemctl bind {{eenheid}} /{{pad/naar/host_map}} /{{pad/naar/eenheid_map}}`

- Koppel een pad alleen-lezen via een bind-mount in de eenheid:

`systemctl bind {{eenheid}} /{{pad/naar/host_map}} --read-only`

- Maak het doelpad in de eenheid aan voordat er wordt gekoppeld:

`systemctl bind {{eenheid}} /{{pad/naar/host_map}} /{{pad/naar/eenheid_map}} --mkdir`
