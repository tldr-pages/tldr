# apt list

> Toon pakketten.
> Opmerking: Het wordt aanbevolen eerst `apt update` uit te voeren om de lokale pakketindexbestanden te vernieuwen.
> Meer informatie: <https://manned.org/apt.8>.

- Toon alle beschikbare pakketten:

`apt list`

- Toon pakketten alleen op naam (ondersteunt wildcards zoals `*`):

`apt list {{pakket}}`

- Toon geïnstalleerde pakketten:

`apt list {{[-i|--installed]}}`

- Toon pakketten waarvoor een upgrade beschikbaar is:

`apt list {{[-u|--upgradable]}}`
