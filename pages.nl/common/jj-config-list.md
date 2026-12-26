# jj config list

> Toon de in configuratiebestanden ingestelde variabelen, samen met hun waarden.
> Zie ook: `jj config get`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-config-list>.

- Toon alle configuratievariabelen en hun waarden:

`jj config {{[l|list]}}`

- Toon een specifieke configuratieoptie:

`jj config {{[l|list]}} {{naam}}`

- Toon configuratievariabelen op gebruikersniveau:

`jj config {{[l|list]}} --user`

- Toon configuratievariabelen op repositoryniveau:

`jj config {{[l|list]}} --repo`

- Toon configuratievariabelen inclusief de ingebouwde standaardwaarden:

`jj config {{[l|list]}} --include-defaults`

- Toon configuratievariabelen inclusief overschreven waarden:

`jj config {{[l|list]}} --include-overridden`

- Toon configuratievariabelen met een aangepaste sjabloon:

`jj config {{[l|list]}} {{[-T|--template]}} {{sjabloon}}`
