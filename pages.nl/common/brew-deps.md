# brew deps

> Toon afhankelijkheden van formulae en casks.
> Zie ook: `brew leaves`.
> Meer informatie: <https://docs.brew.sh/Manpage#deps-options-formulacask->.

- Toon de afhankelijkheden van een formula:

`brew deps {{formula}}`

- Toon alleen de afhankelijkheden die direct in een formula zijn gedeclareerd:

`brew deps {{[-1|--direct]}} {{formula}}`

- Toon de afhankelijkheden van een formula als boomstructuur:

`brew deps --tree {{formula}}`

- Toon de afhankelijkheden die door meerdere formulae worden gedeeld:

`brew deps {{formula1 formula2 ...}}`

- Toon de afhankelijkheden van een van meerdere formulae:

`brew deps --union {{formula1 formula2 ...}}`

- Neem build-afhankelijkheden mee en markeer ze in de uitvoer:

`brew deps --include-build --annotate {{formula}}`

- Toon de afhankelijkheden van alle geïnstalleerde formulae:

`brew deps --installed`

- Toon de help:

`brew deps {{[-h|--help]}}`
