# apt autoclean

> Ruim de lokale repository op van opgehaalde pakketbestanden die niet meer gedownload kunnen worden.
> In tegenstelling tot `apt clean` blijven bestanden die nog beschikbaar zijn behouden, zodat de cache niet ongecontroleerd groeit.
> Zie ook: `apt clean`.
> Meer informatie: <https://manned.org/apt.8>.

- Verwijder verouderde pakketbestanden uit de lokale cache:

`sudo apt autoclean`

- Simuleer het verwijderen van verouderde pakketbestanden zonder iets te verwijderen:

`apt autoclean {{[-s|--simulate]}}`

- Verwijder verouderde pakketbestanden stil, met uitvoer die geschikt is voor logging:

`sudo apt autoclean {{[-q|--quiet]}}`

- Verwijder verouderde pakketbestanden met een specifiek configuratiebestand:

`sudo apt autoclean {{[-c|--config-file]}} {{pad/naar/apt.conf}}`
