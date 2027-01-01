# git restore

> Herstel bestanden in de werkmap. Vereist Git-versie 2.23+.
> Zie ook: `git checkout`, `git reset`.
> Meer informatie: <https://git-scm.com/docs/git-restore>.

- Herstel een niet-gestaged bestand naar de gestagede versie:

`git restore {{pad/naar/bestand}}`

- Herstel een niet-gestaged bestand naar de versie van een specifieke commit:

`git restore {{[-s|--source]}} {{commit}} {{pad/naar/bestand}}`

- Verwerp alle niet-gestagede wijzigingen in gevolgde bestanden:

`git restore :/`

- Haal een bestand uit de staging:

`git restore {{[-S|--staged]}} {{pad/naar/bestand}}`

- Haal alle bestanden uit de staging:

`git restore {{[-S|--staged]}} :/`

- Verwerp alle wijzigingen in bestanden, zowel gestaged als niet-gestaged:

`git restore {{[-W|--worktree]}} {{[-S|--staged]}} :/`

- Selecteer interactief delen van bestanden om te herstellen:

`git restore {{[-p|--patch]}}`
