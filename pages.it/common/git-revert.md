# git revert

> Crea nuovi commit che invertono gli effetti di commit precedenti.
> Maggiori informazioni: <https://git-scm.com/docs/git-revert>.

- Inverti il commit più recente:

`git revert HEAD`

- Inverti il quintultimo commit:

`git revert HEAD~4`

- Inverti uno specifico commit:

`git revert {{0c01a9}}`

- Inverti più commit:

`git revert {{nome_ramo~5}}..{{nome_ramo~2}}`

- Non creare nuovi commit, modifica solo l'albero di lavoro:

`git revert {{[-n|--no-commit]}} {{0c01a9}}..{{9a1743}}`

- Annulla un revert dopo un conflitto di unione:

`git revert --abort`
