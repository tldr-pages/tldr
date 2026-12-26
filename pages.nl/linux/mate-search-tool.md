# mate-search-tool

> Zoek bestanden in de MATE-desktopomgeving.
> Meer informatie: <https://manned.org/mate-search-tool>.

- Zoek bestanden waarvan de naam een specifieke tekenreeks bevat in een specifieke map:

`mate-search-tool --named={{tekenreeks}} --path={{pad/naar/map}}`

- Zoek bestanden zonder te wachten op bevestiging van de gebruiker:

`mate-search-tool --start --named={{tekenreeks}} --path={{pad/naar/map}}`

- Zoek bestanden waarvan de naam overeenkomt met een specifieke `regex`:

`mate-search-tool --start --regex={{tekenreeks}} --path={{pad/naar/map}}`

- Stel een sorteervolgorde in voor de zoekresultaten:

`mate-search-tool --start --named={{tekenreeks}} --path={{pad/naar/map}} --sortby={{name|folder|size|type|date}}`

- Stel een aflopende sorteervolgorde in:

`mate-search-tool --start --named={{tekenreeks}} --path={{pad/naar/map}} --descending`

- Zoek bestanden van een specifieke gebruiker/groep:

`mate-search-tool --start --{{user|group}}={{waarde}} --path={{pad/naar/map}}`
