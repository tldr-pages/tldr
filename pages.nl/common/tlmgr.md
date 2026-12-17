# tlmgr

> Beheer pakketten en configuratie-opties van een bestaande TeX Live-installatie.
> Sommige subcommando's zoals `paper` hebben hun eigen documentatie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#NAME>.

- Installeer een pakket en zijn afhankelijkheden:

`tlmgr install {{pakket}}`

- Verwijder een pakket en zijn afhankelijkheden:

`tlmgr remove {{pakket}}`

- Toon informatie over een pakket:

`tlmgr info {{pakket}}`

- Werk alle pakketten bij:

`tlmgr update --all`

- Toon mogelijke updates zonder iets bij te werken:

`tlmgr update --list`

- Start een GUI-versie van tlmgr:

`tlmgr gui`

- Toon alle TeX Live-configuraties:

`tlmgr conf`
