# apt clean

> Maak de lokale repository van opgehaalde pakketbestanden leeg.
> Meer informatie: <https://manned.org/apt.8>.

- Verwijder alle gedownloade pakketbestanden uit de lokale cache:

`sudo apt clean`

- Simuleer het leegmaken van de pakketcache zonder bestanden te verwijderen:

`apt clean {{[-s|--simulate]}}`

- Verwijder pakketbestanden stil, met uitvoer die geschikt is voor logging:

`sudo apt clean {{[-q|--quiet]}}`

- Verwijder pakketbestanden met een aangepast configuratiebestand:

`sudo apt clean {{[-c|--config-file]}} {{pad/naar/apt.conf}}`

- Verwijder pakketbestanden uit een specifieke cachemap:

`sudo apt clean -o {{Dir::Cache::Archives}}={{pad/naar/map}}`
