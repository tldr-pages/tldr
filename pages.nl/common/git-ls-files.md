# git ls-files

> Toon informatie over bestanden in de index en de werkmap.
> Meer informatie: <https://git-scm.com/docs/git-ls-files>.

- Toon verwijderde bestanden:

`git ls-files {{[-d|--deleted]}}`

- Toon gewijzigde en verwijderde bestanden:

`git ls-files {{[-m|--modified]}}`

- Toon genegeerde en niet-gevolgde bestanden:

`git ls-files {{[-o|--others]}}`

- Toon niet-gevolgde bestanden die niet genegeerd worden:

`git ls-files {{[-o|--others]}} --exclude-standard`
