# systemctl show

> Toon eigenschappen van eenheden of van systemd zelf.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#show%20PATTERN%E2%80%A6%7CJOB%E2%80%A6>.

- Toon eigenschappen van de systeemservicemanager:

`systemctl show`

- Toon eigenschappen van de gebruikersservicemanager:

`systemctl show --user`

- Toon eigenschappen van een specifieke eenheid:

`systemctl show {{eenheid}}`

- Toon eigenschappen van een specifieke gebruikerseenheid:

`systemctl show {{eenheid}} --user`

- Neem lege eigenschappen op in de lijst:

`systemctl show {{[-a|--all]}}`

- Toon alleen de opgegeven eigenschappen:

`systemctl show {{eenheid}} {{[-p|--property]}} {{Wants,Conflicts,...}}`
