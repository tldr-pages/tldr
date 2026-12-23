# systemd-repart

> Laat partities automatisch groeien en voeg ze toe.
> Laat partities groeien en voegt ze toe op basis van de configuratiebestanden beschreven in repart.d.
> Verandert de grootte van het bestandssysteem op de partitie niet automatisch. Zie systemd-growfs om het bestandssysteem uit te breiden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-repart.html>.

- Laat de rootpartitie (/) groeien tot alle beschikbare schijfruimte:

`systemd-repart`

- Simuleer het herpartitioneren en toon de wijzigingen zonder ze toe te passen:

`systemd-repart --dry-run yes`

- Laat de rootpartitie groeien tot 10 gigabyte:

`systemd-repart --size 10G --root /`
