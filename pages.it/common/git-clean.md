# git clean

> Elimina i file non tracciati da Git dall'albero di lavoro.
> Maggiori informazioni: <https://git-scm.com/docs/git-clean>.

- Elimina in modo interattivo i file non tracciati:

`git clean {{[-i|--interactive]}}`

- Simula la pulizia, mostrando quali file verrebbero eliminati:

`git clean {{[-n|--dry-run]}}`

- Forza l'eliminazione immediata di tutti i file non tracciati:

`git clean {{[-f|--force]}}`

- Elimina le [d]irectory non tracciate:

`git clean {{[-f|--force]}} -d`

- Elimina solo i file non tracciati che corrispondono a percorsi o pattern `glob` specifici:

`git clean {{[-f|--force]}} -- {{percorso/della/directory}} '{{*.ext}}'`

- Elimina i file non tracciati tranne quelli che corrispondono ai pattern indicati:

`git clean {{[-f|--force]}} {{[-e|--exclude]}} '{{*.ext}}' {{[-e|--exclude]}} {{percorso/della/directory}}/`

- Elimina i file non tracciati e quelli esclusi (elencati in `.gitignore` e `.git/info/exclude`):

`git clean {{[-f|--force]}} -x`
