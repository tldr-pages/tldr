# git archive

> Maak een archief van bestanden uit een tree.
> Meer informatie: <https://git-scm.com/docs/git-archive>.

- Maak een `.tar`-archief van de inhoud van de huidige `HEAD` en toon het op `stdout`:

`git archive {{[-v|--verbose]}} HEAD`

- Gebruik het Zip-formaat en toon uitgebreid de voortgang:

`git archive {{[-v|--verbose]}} --format zip HEAD`

- Schrijf het Zip-archief naar een specifiek bestand:

`git archive {{[-v|--verbose]}} {{[-o|--output]}} {{pad/naar/bestand.zip}} HEAD`

- Maak een `.tar`-archief van de inhoud van de laatste commit van een specifieke branch:

`git archive {{[-o|--output]}} {{pad/naar/bestand.tar}} {{branch_naam}}`

- Gebruik de inhoud van een specifieke map:

`git archive {{[-o|--output]}} {{pad/naar/bestand.tar}} HEAD:{{pad/naar/map}}`

- Voeg een pad vooraan toe aan elk bestand zodat het in een specifieke map wordt gearchiveerd:

`git archive {{[-o|--output]}} {{pad/naar/bestand.tar}} --prefix {{pad/naar/voorvoegsel}}/ HEAD`
