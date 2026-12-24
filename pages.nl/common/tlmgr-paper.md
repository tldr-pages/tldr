# tlmgr paper

> Beheer de papierformaatopties van een TeX Live-installatie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#paper>.

- Toon het standaardpapierformaat dat door alle TeX Live-programma's wordt gebruikt:

`tlmgr paper`

- Stel het standaardpapierformaat voor alle TeX Live-programma's in op A4:

`sudo tlmgr paper {{a4}}`

- Toon het standaardpapierformaat dat door een specifiek TeX Live-programma wordt gebruikt:

`tlmgr {{pdftex}} paper`

- Stel het standaardpapierformaat voor een specifiek TeX Live-programma in op A4:

`sudo tlmgr {{pdftex}} paper {{a4}}`

- Toon alle beschikbare papierformaten voor een specifiek TeX Live-programma:

`tlmgr {{pdftex}} paper --list`

- Dump het standaardpapierformaat van alle TeX Live-programma's in JSON-formaat:

`tlmgr paper --json`
