# git add

> Aggiungi file modificati all'area di stage per un commit.
> Maggiori informazioni: <https://git-scm.com/docs/git-add>.

- Aggiungi un file all'area di stage:

`git add {{percorso/del/file}}`

- Aggiungi parti di file all'area di stage in modo interattivo:

`git add {{[-p|--patch]}}`

- Aggiungi tutti i file (tracciati e non tracciati):

`git add {{[-A|--all]}}`

- Aggiungi ricorsivamente tutti i file a partire dalla directory corrente:

`git add .`

- Aggiungi solo i file già tracciati:

`git add {{[-u|--update]}}`

- Aggiungi un file ignorato:

`git add {{[-f|--force]}} {{percorso/del/file}}`

- Aggiungi parti di un dato file all'area di stage in modo interattivo:

`git add {{[-p|--patch]}} {{percorso/del/file}}`

- Aggiungi file all'area di stage in modo interattivo:

`git add {{[-i|--interactive]}}`
