# tlmgr check

> Controleer de consistentie van een TeX Live-installatie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#check-option...-depends-executes-files-runfiles-texmfdbs-all>.

- Controleer de consistentie van de hele TeX Live-installatie:

`tlmgr check all`

- Controleer de consistentie van alle TeX Live-informatie in uitgebreide modus:

`tlmgr check all -v`

- Controleer op ontbrekende afhankelijkheden:

`tlmgr check depends`

- Controleer of alle TeX Live-uitvoerbare bestanden aanwezig zijn:

`tlmgr check executes`

- Controleer of alle bestanden uit de lokale TLPDB aanwezig zijn:

`tlmgr check files`

- Controleer op dubbele bestandsnamen in de runfiles-secties:

`tlmgr check runfiles`
