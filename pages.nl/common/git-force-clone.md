# git force-clone

> Krijg de basisfunctionaliteit van `git clone`, maar als de doelrepository al bestaat, wordt deze geforceerd gereset zodat ze op een kloon van de remote lijkt.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-force-clone>.

- Kloon een Git-repository naar een nieuwe map:

`git force-clone {{externe_repository_locatie}} {{pad/naar/map}}`

- Kloon een Git-repository naar een nieuwe map en check een specifieke branch uit:

`git force-clone {{[-b|--branch]}} {{branch_naam}} {{externe_repository_locatie}} {{pad/naar/map}}`
