# npm search

> Zoek naar pakketten in de `npm`-registry.
> Meer informatie: <https://docs.npmjs.com/cli/npm-search/>.

- Zoek een pakket op naam:

`npm {{[s|search]}} {{pakket}}`

- Zoek pakketten op een specifiek trefwoord:

`npm {{[s|search]}} {{trefwoord}}`

- Zoek pakketten, inclusief gedetailleerde informatie (bijv. beschrijving, auteur, versie):

`npm {{[s|search]}} {{pakket}} --long`

- Zoek pakketten die door een specifieke auteur worden onderhouden:

`npm {{[s|search]}} --author {{auteur}}`

- Zoek pakketten van een specifieke organisatie:

`npm {{[s|search]}} --scope {{organisatie}}`

- Zoek pakketten met een specifieke combinatie van zoektermen:

`npm {{[s|search]}} {{term1 term2 ...}}`
