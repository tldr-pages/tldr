# git merge

> Unisci (merge) rami.
> Maggiori informazioni: <https://git-scm.com/docs/git-merge>.

- Unisci dei rami al ramo corrente:

`git merge {{nome_ramo1 nome_ramo2 ...}}`

- Modifica il messaggio di unione:

`git merge {{[-e|--edit]}} {{nome_ramo}}`

- Unisci un ramo creando un commit di unione:

`git merge --no-ff {{nome_ramo}}`

- Aggiungi all'area di stage il risultato dell'unione di un ramo senza creare un commit:

`git merge --squash {{nome_ramo}}`

- Interrompi un'unione in caso di conflitti:

`git merge --abort`

- Unisci usando una strategia specifica:

`git merge {{[-s|--strategy]}} {{strategia}} {{[-X|--strategy-option]}} {{opzione_strategia}} {{nome_ramo}}`
