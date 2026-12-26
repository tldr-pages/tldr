# tlmgr update

> Werk TeX Live-pakketten bij.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#update-option...-pkg>.

- Werk alle TeX Live-pakketten bij:

`sudo tlmgr update --all`

- Werk tlmgr zelf bij:

`sudo tlmgr update --self`

- Werk een specifiek pakket bij:

`sudo tlmgr update {{pakket}}`

- Werk alles bij behalve een specifiek pakket:

`sudo tlmgr update --all --exclude {{pakket}}`

- Werk alle pakketten bij en maak een back-up van de huidige pakketten:

`sudo tlmgr update --all --backup`

- Werk een specifiek pakket bij zonder zijn afhankelijkheden bij te werken:

`sudo tlmgr update --no-depends {{pakket}}`

- Simuleer het bijwerken van alle pakketten zonder wijzigingen aan te brengen:

`sudo tlmgr update --all --dry-run`
