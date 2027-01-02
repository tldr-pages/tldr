# git ls-tree

> Toon de inhoud van een tree-object.
> Meer informatie: <https://git-scm.com/docs/git-ls-tree>.

- Toon de inhoud van de tree van een branch:

`git ls-tree {{branch_naam}}`

- Toon de inhoud van de tree van een commit, recursief in subtrees:

`git ls-tree -r {{commit_hash}}`

- Toon alleen de bestandsnamen van de tree van een commit:

`git ls-tree --name-only {{commit_hash}}`

- Toon de bestandsnamen van de huidige branch-head in een boomstructuur (Opmerking: `tree --fromfile` wordt niet ondersteund op Windows):

`git ls-tree -r --name-only HEAD | tree --fromfile`
