# git format-patch

> Bereid `.patch`-bestanden voor. Handig bij het elders e-mailen van commits.
> Zie ook: `git am`.
> Meer informatie: <https://git-scm.com/docs/git-format-patch>.

- Maak een automatisch benoemd `.patch`-bestand voor alle nog niet gepushte commits:

`git format-patch {{origin}}`

- Schrijf een `.patch`-bestand voor alle commits tussen 2 revisies naar `stdout`:

`git format-patch {{revisie_1}}..{{revisie_2}}`

- Schrijf een `.patch`-bestand voor de `n` laatste commits:

`git format-patch -{{n}}`
