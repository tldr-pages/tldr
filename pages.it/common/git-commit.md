# git commit

> Committa file nel repository.
> Maggiori informazioni: <https://git-scm.com/docs/git-commit>.

- Apri un editor per scrivere un messaggio e committa i file nell'area di stage:

`git commit`

- Committa i file nell'area di stage con il messaggio specificato:

`git commit {{[-m|--message]}} "{{messaggio}}"`

- Committa i file nell'area di stage con un messaggio letto da un file:

`git commit {{[-F|--file]}} {{percorso/del/file_messaggio_commit}}`

- Aggiungi automaticamente all'area di stage tutti i file modificati e cancellati e committali:

`git commit {{[-a|--all]}} {{[-m|--message]}} "{{messaggio}}"`

- Committa i file nell'area di stage e firmali con la chiave GPG specificata (o quella definita nel file di configurazione se `id_chiave` non è specificato):

`git commit {{[-S|--gpg-sign=]}}{{id_chiave}} {{[-m|--message]}} "{{messaggio}}"`

- Aggiorna l'ultimo commit aggiungendo le modifiche nell'area di stage, cambiando l'hash del commit, e apri un editor per modificare il messaggio:

`git commit --amend`

- Committa solo file specifici (già nell'area di stage):

`git commit {{percorso/del/file1 percorso/del/file2 ...}}`

- Crea un commit con il messaggio e la descrizione specificati:

`git commit {{[-m|--message]}} "{{messaggio}}" {{[-m|--message]}} "{{descrizione}}"`
