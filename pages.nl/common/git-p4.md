# git p4

> Importeer uit en dien in bij Perforce-repositories.
> Meer informatie: <https://git-scm.com/docs/git-p4>.

- Kloon een Perforce-depot naar een nieuwe Git-repository:

`git p4 clone {{pad/naar/p4_depot}}`

- Synchroniseer wijzigingen uit Perforce naar de huidige Git-repository:

`git p4 sync {{pad/naar/p4_depot}}`

- Rebase lokale commits bovenop de laatste Perforce-wijzigingen:

`git p4 rebase`

- Dien Git-wijzigingen terug in bij Perforce:

`git p4 submit`

- Kloon de volledige Perforce-geschiedenis in plaats van alleen de laatste changelist:

`git p4 clone {{pad/naar/p4_depot}}@all`
