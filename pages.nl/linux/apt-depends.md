# apt depends

> Toon een lijst van elke afhankelijkheid van een pakket en alle andere pakketten die aan die afhankelijkheid kunnen voldoen.
> Zie ook: `apt rdepends`.
> Meer informatie: <https://manned.org/apt-cache.8>.

- Toon alle afhankelijkheden van een specifiek pakket:

`apt depends {{pakket}}`

- Toon de afhankelijkheden van meerdere pakketten:

`apt depends {{pakket1 pakket2 ...}}`

- Toon alleen belangrijke afhankelijkheden (`Depends` en `PreDepends`):

`apt depends {{[-i|--important]}} {{pakket}}`

- Toon alleen geïnstalleerde afhankelijkheden:

`apt depends --installed {{pakket}}`

- Toon recursief de afhankelijkheden van afhankelijkheden:

`apt depends --recurse {{pakket}}`
