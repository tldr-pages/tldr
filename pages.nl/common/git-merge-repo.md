# git merge-repo

> Voeg de geschiedenis van twee repositories samen.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-merge-repo>.

- Voeg een branch van een repository samen met de map van de huidige repository:

`git merge-repo {{pad/naar/repo}} {{branch_naam}} {{pad/naar/map}}`

- Voeg een branch van een externe repository samen met de map van de huidige repository, zonder de geschiedenis te behouden:

`git merge-repo {{pad/naar/externe_repo}} {{branch_naam}} .`
