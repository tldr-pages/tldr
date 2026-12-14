# git restore

> Ripristina i file dell'albero di lavoro. Richiede Git 2.23 o successivo.
> Vedi anche: `git checkout`, `git reset`.
> Maggiori informazioni: <https://git-scm.com/docs/git-restore>.

- Ripristina un file non nell'area di stage alla versione presente nell'area di stage:

`git restore {{percorso/del/file}}`

- Ripristina un file non nell'area di stage alla versione di uno specifico commit:

`git restore {{[-s|--source]}} {{commit}} {{percorso/del/file}}`

- Annulla tutte le modifiche ai file tracciati non aggiunte all'area di stage:

`git restore :/`

- Rimuovi un file dall'area di stage:

`git restore {{[-S|--staged]}} {{percorso/del/file}}`

- Rimuovi tutti i file dall'area di stage:

`git restore {{[-S|--staged]}} :/`

- Annulla tutte le modifiche ai file, sia nell'area di stage che fuori:

`git restore {{[-W|--worktree]}} {{[-S|--staged]}} :/`

- Seleziona in modo interattivo le parti di file da ripristinare:

`git restore {{[-p|--patch]}}`
