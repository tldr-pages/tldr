# git commit-tree

> Laag-niveauhulpprogramma om commit-objecten aan te maken.
> Zie ook: `git commit`.
> Meer informatie: <https://git-scm.com/docs/git-commit-tree>.

- Maak een commit-object aan met het opgegeven bericht:

`git commit-tree {{tree}} -m "{{bericht}}"`

- Maak een commit-object aan en lees het bericht uit een bestand (gebruik `-` voor `stdin`):

`git commit-tree {{tree}} -F {{pad/naar/bestand}}`

- Maak een met GPG ondertekend commit-object aan:

`git commit-tree {{tree}} -m "{{bericht}}" {{[-S|--gpg-sign]}}`

- Maak een commit-object aan met het opgegeven bovenliggende commit-object:

`git commit-tree {{tree}} -m "{{bericht}}" -p {{bovenliggende_commit_sha}}`
