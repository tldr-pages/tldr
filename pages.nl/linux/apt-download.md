# apt download

> Download binaire pakketten naar de huidige map zonder ze te installeren.
> Meer informatie: <https://manned.org/apt.8>.

- Download een pakket:

`apt download {{pakket}}`

- Download meerdere pakketten:

`apt download {{pakket1 pakket2 ...}}`

- Download een specifieke versie van een pakket:

`apt download {{pakket}}={{versie}}`

- Download een pakket uit een specifieke release:

`apt download {{pakket}}/{{release}}`

- Toon de URI's van de pakketbestanden in plaats van ze te downloaden:

`apt download --print-uris {{pakket}}`
