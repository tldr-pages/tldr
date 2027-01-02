# git status

> Toon de wijzigingen in bestanden in een Git-repository.
> Toon gewijzigde, toegevoegde en verwijderde bestanden ten opzichte van de momenteel uitgecheckte commit.
> Meer informatie: <https://git-scm.com/docs/git-status>.

- Toon niet-gevolgde en gewijzigde bestanden die nog niet voor een commit zijn toegevoegd:

`git status`

- Toon de uitvoer in kort formaat:

`git status {{[-s|--short]}}`

- Toon de uitvoer in kort formaat samen met branchinformatie:

`git status {{[-sb|--short --branch]}}`

- Toon de wijzigingen in gestagede bestanden (zoals `git diff --cached`):

`git status {{[-v|--verbose]}}`

- Toon de wijzigingen in alle gevolgde bestanden (zoals `git diff HEAD`):

`git status {{[-vv|--verbose --verbose]}}`

- Toon het aantal items dat momenteel is gestasht:

`git status --show-stash`

- Toon geen niet-gevolgde bestanden in de uitvoer:

`git status {{[-uno|--untracked-files=no]}}`
