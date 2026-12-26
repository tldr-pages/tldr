# git remote

> Gestisci i collegamenti remoti ("remote") di un repository locale.
> Maggiori informazioni: <https://git-scm.com/docs/git-remote>.

- Mostra l'elenco dei collegamenti remoti, con il loro nome e URL:

`git remote {{[-v|--verbose]}}`

- Mostra informazioni su un remote:

`git remote show {{nome_remote}}`

- Aggiungi un remote:

`git remote add {{nome_remote}} {{url_remote}}`

- Modifica l'URL di un remote (usa `--add` per preservare l'URL esistente):

`git remote set-url {{nome_remote}} {{nuovo_url}}`

- Imposta un remote per il push diverso da quello per il fetch:

`git remote set-url {{nome_remote}} {{nuovo_url}} --push`

- Mostra l'URL di un remote:

`git remote get-url {{nome_remote}}`

- Elimina un remote:

`git remote remove {{nome_remote}}`

- Rinomina un remote:

`git remote rename {{vecchio_nome}} {{nuovo_nome}}`
