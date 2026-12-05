# git branch

> Il principale comando Git per lavorare con i rami.
> Maggiori informazioni: <https://git-scm.com/docs/git-branch>.

- Elenca tutti i rami (locali e remoti; il ramo corrente è evidenziato da `*`):

`git branch {{[-a|--all]}}`

- Elenca i rami che includono uno specifico commit nella loro cronologia:

`git branch {{[-a|--all]}} --contains {{hash_commit}}`

- Mostra il nome del ramo corrente:

`git branch --show-current`

- Crea un nuovo ramo a partire dal commit corrente:

`git branch {{nome_ramo}}`

- Crea un nuovo ramo a partire da uno specifico commit:

`git branch {{nome_ramo}} {{hash_commit}}`

- Rinomina un ramo:

`git branch {{[-m|--move]}} {{vecchio_nome_ramo}} {{nuovo_nome_ramo}}`

- Cancella un ramo locale (prima devi passare a un ramo diverso):

`git branch {{[-d|--delete]}} {{nome_ramo}}`

- Cancella un ramo remoto:

`git push {{nome_remote}} {{[-d|--delete]}} {{nome_ramo_remoto}}`
