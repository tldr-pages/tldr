# jj util

> Zelden gebruikte hulpcommando's voor Jujutsu.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-util>.

- Genereer een shell-completionscript:

`jj util completion {{bash|fish|nushell|zsh}}`

- Voer een extern commando uit in de werkruimte (handig voor het maken van aliassen):

`jj util exec -- {{commando}}`

- Voer garbage collection uit op verouderde objecten en verlaten operaties die ouder zijn dan 2 weken:

`jj util gc`

- Voer garbage collection direct uit zonder de standaard verlooptermijn af te wachten:

`jj util gc --expire now`

- Maak expliciet een snapshot van de werkkopie:

`jj util snapshot`

- Toon het JSON-schema voor het configuratieformaat van Jujutsu:

`jj util config-schema`

- Toon de naam van de backend die in de huidige repository wordt gebruikt:

`jj util backend name`

- Installeer de man-pagina's van Jujutsu in een map:

`jj util install-man-pages {{pad/naar/map}}`
