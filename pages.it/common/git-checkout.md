# git checkout

> Passa a un ramo o ripristina percorsi nell'albero di lavoro.
> Maggiori informazioni: <https://git-scm.com/docs/git-checkout>.

- Crea e passa a un nuovo ramo:

`git checkout -b {{nome_ramo}}`

- Crea e passa a un nuovo ramo a partire dal riferimento specificato (ramo, remote/ramo e tag sono esempi di riferimenti validi):

`git checkout -b {{nome_ramo}} {{riferimento}}`

- Passa a un ramo locale esistente:

`git checkout {{nome_ramo}}`

- Passa al ramo su cui ci si trovava in precedenza:

`git checkout -`

- Passa a un ramo remoto esistente:

`git checkout {{[-t|--track]}} {{nome_repository_remoto}}/{{nome_ramo}}`

- Annulla tutte le modifiche nella directory corrente non aggiunte all'area di stage (vedi `git reset` per altri comandi di annullamento):

`git checkout .`

- Annulla le modifiche di un dato file non aggiunte all'area di stage:

`git checkout {{percorso/del/file}}`

- Sostituisci un file nella directory corrente con la versione committata in un dato ramo:

`git checkout {{nome_ramo}} -- {{percorso/del/file}}`
