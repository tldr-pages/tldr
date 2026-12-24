# git

> Sistema di controllo versione distribuito.
> Alcuni comandi aggiuntivi, come `commit`, `add`, `branch`, `switch`, `push`, ecc., hanno la propria documentazione.
> Maggiori informazioni: <https://git-scm.com/docs/git>.

- Crea un repository Git vuoto:

`git init`

- Clona un repository Git remoto da internet:

`git clone {{https://example.com/repo.git}}`

- Mostra lo stato del repository locale:

`git status`

- Aggiungi tutte le modifiche all'area di stage per un commit:

`git add {{[-A|--all]}}`

- Committa le modifiche nella cronologia delle versioni:

`git commit {{[-m|--message]}} {{testo_messaggio}}`

- Invia i commit locali a un repository remoto:

`git push`

- Scarica le modifiche effettuate su un repository remoto:

`git pull`

- Ripristina tutto com'era nell'ultimo commit:

`git reset --hard; git clean {{[-f|--force]}}`
