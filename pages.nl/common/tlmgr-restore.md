# tlmgr restore

> Herstel pakketback-ups die met `tlmgr backup` zijn gemaakt.
> De standaard back-upmap wordt opgegeven door de optie `backupdir` en kan worden opgevraagd met `tlmgr option`.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#restore>.

- Toon alle beschikbare back-uprevisies voor alle pakketten:

`tlmgr restore`

- Toon alle beschikbare back-uprevisies voor een specifiek pakket:

`tlmgr restore {{pakket}}`

- Herstel een specifieke revisie van een specifiek pakket:

`tlmgr restore {{pakket}} {{revisie}}`

- Herstel de nieuwste revisie van alle pakketten waarvan een back-up is gemaakt:

`tlmgr restore --all`

- Herstel een pakket vanuit een aangepaste back-upmap:

`tlmgr restore {{pakket}} {{revisie}} --backupdir {{pad/naar/back-upmap}}`

- Simuleer een herstel en toon alle acties die zouden worden uitgevoerd:

`tlmgr restore --dry-run {{pakket}} {{revisie}}`
