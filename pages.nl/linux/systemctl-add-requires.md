# systemctl add-requires

> Voeg `Requires`-afhankelijkheden aan een target toe voor een of meer eenheden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#add-wants%20TARGET%20UNIT%E2%80%A6>.

- Voeg een `Requires`-afhankelijkheid van een target naar een eenheid toe:

`systemctl add-requires {{doel}} {{eenheid}}`

- Voeg meerdere `Requires`-afhankelijkheden tegelijk toe:

`systemctl add-requires {{doel}} {{eenheid1 eenheid2 ...}}`

- Voeg een `Requires`-afhankelijkheid op gebruikersniveau toe:

`systemctl add-requires {{doel}} {{eenheid}} --user`
