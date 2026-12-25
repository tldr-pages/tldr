# systemd-analyze

> Analyseer en debug de systeembeheerder.
> Toon tijdsdetails over het opstartproces van eenheden (services, mountpunten, apparaten, sockets).
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Toon de laatste opstarttijd van het systeem:

`systemd-analyze`

- Toon alle draaiende eenheden, gesorteerd op de tijd die ze nodig hadden om te initialiseren:

`systemd-analyze blame`

- Toon een boom van de tijdkritieke keten van opstarteenheden:

`systemd-analyze critical-chain`

- Maak een SVG-bestand dat toont wanneer elke systeemservice startte, met nadruk op de tijd die ze aan initialisatie besteedden:

`systemd-analyze plot >{{pad/naar/bestand.svg}}`

- Teken een afhankelijkheidsgrafiek en converteer deze naar een SVG-bestand:

`systemd-analyze dot | dot -T {{svg}} >{{pad/naar/bestand.svg}}`

- Toon beveiligingsscores van draaiende eenheden:

`systemd-analyze security`

- Bekijk alle udev-regels samen zonder commentaar te tonen:

`systemd-analyze cat-config udev/rules.d --tldr`
