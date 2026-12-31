# apt source

> Download en pak de broncode van pakketten uit.
> Opmerking: Vereist `deb-src`-regels in de geconfigureerde pakketbronnen.
> Meer informatie: <https://manned.org/apt.8>.

- Download en pak de broncode van een pakket uit in de huidige map:

`apt source {{pakket}}`

- Download en pak de broncode van meerdere pakketten uit:

`apt source {{pakket1 pakket2 ...}}`

- Download en pak een specifieke versie van de broncode van een pakket uit:

`apt source {{pakket}}={{versie}}`

- Download en pak de broncode van een pakket uit een specifieke release uit:

`apt source {{pakket}}/{{release}}`

- Download de bronarchieven zonder ze uit te pakken:

`apt source {{[-d|--download-only]}} {{pakket}}`

- Toon de URI's van de bronbestanden in plaats van ze te downloaden:

`apt source --print-uris {{pakket}}`
