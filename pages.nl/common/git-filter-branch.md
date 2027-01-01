# git filter-branch

> Wijzig de branchgeschiedenis, bijvoorbeeld door bestanden te verwijderen.
> Meer informatie: <https://git-scm.com/docs/git-filter-branch>.

- Verwijder een bestand uit alle commits:

`git filter-branch --tree-filter 'rm {{[-f|--force]}} {{bestand}}' HEAD`

- Werk het e-mailadres van de auteur bij:

`git filter-branch --env-filter 'GIT_AUTHOR_EMAIL={{nieuw_e-mailadres}}' HEAD`

- Verwijder een map uit de geschiedenis:

`git filter-branch --tree-filter 'rm {{[-rf|--recursive --force]}} {{pad/naar/map}}' HEAD`
