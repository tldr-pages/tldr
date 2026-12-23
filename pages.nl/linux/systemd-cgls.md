# systemd-cgls

> Toon de inhoud van de geselecteerde Linux-controlegroephiërarchie als boom.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-cgls.html>.

- Toon de volledige controlegroephiërarchie van je systeem:

`systemd-cgls`

- Toon een controlegroepboom van een specifieke resourcecontroller:

`systemd-cgls {{cpu|memory|io}}`

- Toon de controlegroephiërarchie van een of meer systemd-eenheden:

`systemd-cgls {{[-u|--unit]}} {{eenheid1 eenheid2 ...}}`
