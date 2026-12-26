# tlmgr remove

> Verwijder TeX Live-pakketten.
> Standaard wordt van verwijderde pakketten een back-up gemaakt in `./tlpkg/backups` onder de TL-installatiemap.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#remove-option...-pkg>.

- Verwijder een TeX Live-pakket:

`sudo tlmgr remove {{pakket}}`

- Simuleer het verwijderen van een pakket zonder wijzigingen aan te brengen:

`tlmgr remove --dry-run {{pakket}}`

- Verwijder een pakket zonder zijn afhankelijkheden:

`sudo tlmgr remove --no-depends {{pakket}}`

- Verwijder een pakket en maak een back-up in een specifieke map:

`sudo tlmgr remove --backupdir {{pad/naar/map}} {{pakket}}`

- Verwijder heel TeX Live en vraag om bevestiging:

`sudo tlmgr remove --all`
