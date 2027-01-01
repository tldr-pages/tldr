# git diff-tree

> Vergelijk de inhoud en modus van blobs in twee tree-objecten.
> Meer informatie: <https://git-scm.com/docs/git-diff-tree>.

- Vergelijk twee tree-objecten:

`git diff-tree {{tree-ish1}} {{tree-ish2}}`

- Toon de wijzigingen tussen twee specifieke commits:

`git diff-tree -r {{commit1}} {{commit2}}`

- Toon wijzigingen in patchformaat:

`git diff-tree {{[-p|--patch]}} {{tree-ish1}} {{tree-ish2}}`

- Filter wijzigingen op een specifiek pad:

`git diff-tree {{tree-ish1}} {{tree-ish2}} -- {{pad/naar/bestand_of_map}}`
