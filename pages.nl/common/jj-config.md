# jj config

> Beheer configuratieopties.
> Sommige subcommando's, zoals `edit`, `get`, `list`, `path`, `set` en `unset`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-config>.

- Open een editor op het configuratiebestand op gebruikersniveau:

`jj config {{[e|edit]}} --user`

- Haal de waarde van een configuratieoptie op:

`jj config {{[g|get]}} {{naam}}`

- Toon alle configuratievariabelen en hun waarden:

`jj config {{[l|list]}}`

- Toon de waarde van een specifieke configuratieoptie:

`jj config {{[l|list]}} {{naam}}`

- Toon het pad naar het configuratiebestand op gebruikersniveau:

`jj config {{[p|path]}} --user`

- Stel een configuratieoptie in de configuratie op gebruikersniveau in:

`jj config {{[s|set]}} --user {{naam}} {{waarde}}`

- Verwijder een configuratieoptie uit de configuratie op gebruikersniveau:

`jj config {{[u|unset]}} --user {{naam}}`

- Zoek en verwijder verouderde configuratiemappen op repositoryniveau:

`jj config gc`
