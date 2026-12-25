# systemctl add-wants

> Voeg `Wants`-afhankelijkheden aan een target toe voor een of meer eenheden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#add-wants%20TARGET%20UNIT%E2%80%A6>.

- Voeg een `Wants`-afhankelijkheid van een target naar een eenheid toe:

`systemctl add-wants {{doel}} {{eenheid}}`

- Voeg meerdere `Wants`-afhankelijkheden tegelijk toe:

`systemctl add-wants {{doel}} {{eenheid1 eenheid2 ...}}`

- Voeg een `Wants`-afhankelijkheid op gebruikersniveau toe:

`systemctl add-wants {{doel}} {{eenheid}} --user`
