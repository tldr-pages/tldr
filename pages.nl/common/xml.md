# xml

> XMLStarlet Toolkit: bevraag, bewerk, controleer, converteer en transformeer XML-documenten.
> Sommige subcommando's zoals `validate` hebben hun eigen documentatie.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139670224>.

- Toon algemene help, inclusief de lijst met subcommando's:

`xml --help`

- Voer een subcommando uit met invoer uit een bestand of URI, en print naar `stdout`:

`xml {{subcommando}} {{opties}} {{pad/naar/invoer.xml|uri}}`

- Voer een subcommando uit met `stdin` en `stdout`:

`xml {{subcommando}} {{opties}}`

- Voer een subcommando uit met invoer uit een bestand of URI en uitvoer naar een bestand:

`xml {{subcommando}} {{opties}} {{pad/naar/invoer.xml|uri}} >{{pad/naar/uitvoer}}`

- Toon help voor een specifiek subcommando:

`xml {{subcommando}} --help`

- Toon de versie:

`xml --version`
