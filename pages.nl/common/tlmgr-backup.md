# tlmgr backup

> Beheer back-ups van TeX Live-pakketten.
> De standaard back-upmap wordt opgegeven door de optie `backupdir` en kan worden opgevraagd met `tlmgr option`.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#backup>.

- Maak een back-up van een of meer pakketten:

`tlmgr backup {{pakket1 pakket2 ...}}`

- Maak een back-up van alle pakketten:

`tlmgr backup --all`

- Maak een back-up naar een aangepaste map:

`tlmgr backup {{pakket}} --backupdir {{pad/naar/back-upmap}}`

- Verwijder een back-up van een of meer pakketten:

`tlmgr backup clean {{pakket1 pakket2 ...}}`

- Verwijder alle back-ups:

`tlmgr backup clean --all`
