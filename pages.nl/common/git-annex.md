# git annex

> Beheer bestanden met Git, zonder hun inhoud in te checken.
> Wanneer een bestand wordt geannexed, wordt de inhoud verplaatst naar een key-value-opslag en wordt er een symlink gemaakt die naar de inhoud verwijst.
> Meer informatie: <https://git-annex.branchable.com/git-annex/>.

- Initialiseer een repository met Git annex:

`git annex init`

- Voeg een bestand toe:

`git annex add {{pad/naar/bestand_of_map}}`

- Toon de huidige status van een bestand of map:

`git annex status {{pad/naar/bestand_of_map}}`

- Synchroniseer een lokale repository met een remote:

`git annex {{externe_naam}}`

- Haal een bestand of map op:

`git annex get {{pad/naar/bestand_of_map}}`

- Toon de help:

`git annex help`
