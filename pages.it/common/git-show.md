# git show

> Mostra vari tipi di oggetti Git (commit, tag, ecc.).
> Maggiori informazioni: <https://git-scm.com/docs/git-show>.

- Mostra informazioni sull'ultimo commit (hash, messaggio, modifiche e altri metadati):

`git show`

- Mostra informazioni su uno specifico commit, tag o ramo (ad esempio `HEAD` per l'ultimo commit):

`git show {{commit|tag|ramo}}`

- Mostra un riepilogo delle modifiche di uno specifico commit:

`git show --summary {{commit}}`

- Ignora gli spazi bianchi nel confronto delle righe:

`git show {{[-w|--ignore-all-space]}}`

- Mostra il messaggio di un commit su una sola riga, senza mostrare il diff:

`git show --oneline {{[-s|--no-patch]}} {{commit}}`

- Mostra le statistiche delle modifiche ai file (ad esempio righe aggiunte e rimosse):

`git show --stat {{commit}}`

- Mostra un elenco semplificato di tutti i file modificati in un commit (modificati, aggiunti e cancellati):

`git show --name-only {{commit}}`

- Mostra il contenuto di un file a una data revisione (ad esempio un ramo, tag o commit):

`git show {{revisione}}:{{percorso/del/file}}`
