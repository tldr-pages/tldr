# tlmgr install

> Installeer TeX Live-pakketten.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#install-option...-pkg>.

- Installeer een pakket en zijn afhankelijkheden:

`sudo tlmgr install {{pakket}}`

- Installeer een pakket opnieuw:

`sudo tlmgr install --reinstall {{pakket}}`

- Simuleer het installeren van een pakket zonder wijzigingen aan te brengen:

`tlmgr install --dry-run {{pakket}}`

- Installeer een pakket zonder zijn afhankelijkheden:

`sudo tlmgr install --no-depends {{pakket}}`

- Installeer een pakket vanuit een specifiek bestand:

`sudo tlmgr install --file {{pad/naar/pakket}}`
