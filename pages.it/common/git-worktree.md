# git worktree

> Gestisci più alberi di lavoro collegati allo stesso repository.
> Maggiori informazioni: <https://git-scm.com/docs/git-worktree>.

- Aggiungi una nuova directory di lavoro per un ramo con lo stesso nome (creato se non esiste):

`git worktree add {{ramo}}`

- Crea una nuova directory con lo specifico ramo estratto al suo interno:

`git worktree add {{percorso/della/directory}} {{ramo}}`

- Crea una nuova directory con un nuovo ramo estratto al suo interno:

`git worktree add {{percorso/della/directory}} -b {{nuovo_ramo}}`

- Mostra tutte le directory di lavoro (inclusa quella principale):

`git worktree list`

- Sposta un albero di lavoro esistente in una nuova posizione:

`git worktree move {{percorso/del/worktree}} {{percorso/del/nuovo_worktree}}`

- Rimuovi una directory di lavoro e i suoi metadati (solo se non ha modifiche non committate):

`git worktree remove {{percorso/del/worktree}}`

- Rimuovi i metadati di una directory di lavoro cancellata manualmente:

`git worktree prune`
