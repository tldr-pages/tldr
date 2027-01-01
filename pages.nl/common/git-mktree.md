# git mktree

> Bouw een tree-object op basis van tekst in `ls-tree`-formaat.
> Meer informatie: <https://git-scm.com/docs/git-mktree>.

- Bouw een tree-object en controleer of de hash van elk tree-item naar een bestaand object verwijst:

`git mktree`

- Sta ontbrekende objecten toe:

`git mktree --missing`

- Lees de door NUL ([z]ero-teken) afgesloten uitvoer van het tree-object (`git ls-tree -z`):

`git mktree -z`

- Sta het aanmaken van meerdere tree-objecten toe:

`git mktree --batch`

- Sorteer en bouw een tree vanuit `stdin` (de niet-recursieve uitvoer van `git ls-tree` is vereist):

`git <{{pad/naar/tree.txt}} mktree`
