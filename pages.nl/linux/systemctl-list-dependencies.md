# systemctl list-dependencies

> Toon de afhankelijkheidsboom van een eenheid in systemd.
> Zie ook: `systemctl list-units`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-dependencies%20UNIT%E2%80%A6>.

- Toon de afhankelijkheidsboom van `default.target`:

`systemctl list-dependencies`

- Toon de afhankelijkheidsboom van een specifieke eenheid:

`systemctl list-dependencies {{eenheid}}`

- Neem alle afhankelijkheidstypen op (niet alleen `Requires=` en `Wants=`):

`systemctl list-dependencies {{eenheid}} {{[-a|--all]}}`

- Beperk de boom tot een specifiek eenheidstype:

`systemctl list-dependencies {{eenheid}} {{[-t|--type]}} {{service|socket|target|mount|...}}`

- Keer de richting om om eenheden te tonen die van de opgegeven eenheid afhankelijk zijn:

`systemctl list-dependencies {{eenheid}} --reverse`

- Toon de uitvoer zonder kop- of voetregels (voor scripts):

`systemctl list-dependencies {{eenheid}} --no-legend`
