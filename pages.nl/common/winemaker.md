# winemaker

> Genereer buildbestanden om Windows-broncode naar een Winelib-applicatie te porteren.
> Meer informatie: <https://manned.org/winemaker>.

- Genereer buildbestanden voor een broncodeboom (ervan uitgaande dat het een grafische applicatie is):

`winemaker {{pad/naar/bronmap}}`

- Behandel het doel als een consoleapplicatie:

`winemaker --console {{pad/naar/bronmap}}`

- Behandel het doel als een DLL:

`winemaker --dll {{pad/naar/bronmap}}`

- Genereer buildbestanden zonder de originele bronbestanden te wijzigen of te hernoemen:

`winemaker --nosource-fix {{pad/naar/bronmap}}`

- Verwerk een project dat MFC gebruikt:

`winemaker --mfc {{pad/naar/bronmap}}`

- Toon de help:

`winemaker --help`
