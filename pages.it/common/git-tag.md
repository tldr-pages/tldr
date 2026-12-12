# git tag

> Crea, elenca, cancella o verifica tag.
> Un tag è un riferimento statico a un commit.
> Maggiori informazioni: <https://git-scm.com/docs/git-tag>.

- Mostra tutti i tag:

`git tag`

- Crea un tag con un nome, puntandolo al commit corrente:

`git tag {{nome_tag}}`

- Crea un tag con un nome, puntandolo a un dato commit:

`git tag {{nome_tag}} {{commit}}`

- Crea un tag annotato con un messaggio:

`git tag {{nome_tag}} {{[-m|--message]}} {{messaggio_tag}}`

- Cancella un tag, dato il suo nome:

`git tag {{[-d|--delete]}} {{nome_tag}}`

- Scarica i tag aggiornati dal repository remoto:

`git fetch {{[-t|--tags]}}`

- Invia tutti i tag a un repository remoto:

`git push --tags`

- Mostra tutti i tag che contengono un dato commit (`HEAD` se non specificato):

`git tag --contains {{commit}}`
