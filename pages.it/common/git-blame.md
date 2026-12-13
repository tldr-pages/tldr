# git blame

> Mostra hash del commit e ultimo autore per ogni riga di un file.
> Maggiori informazioni: <https://git-scm.com/docs/git-blame>.

- Stampa un file con le informazioni sull'autore (nome dell'autore e hash del commit):

`git blame {{percorso/del/file}}`

- Stampa l'indirizzo email dell'autore al posto del nome:

`git blame {{[-e|--show-email]}} {{percorso/del/file}}`

- Stampa un file con le informazioni sull'autore a uno specifico commit:

`git blame {{commit}} {{percorso/del/file}}`

- Stampa un file con le informazioni sull'autore prima di uno specifico commit:

`git blame {{commit}}~ {{percorso/del/file}}`

- Stampa un file con le informazioni sull'autore a partire da una data riga:

`git blame -L {{123}} {{percorso/del/file}}`

- Annota uno specifico intervallo di righe di un file:

`git blame -L {{riga_iniziale}},{{riga_finale}} {{percorso/del/file}}`

- Annota 10 righe di un file a partire dalla prima riga che corrisponde a un dato testo:

`git blame -L '/{{testo}}/',+10 {{percorso/del/file}}`

- Annota un file ignorando gli spazi bianchi e gli spostamenti di righe:

`git blame -w -C -C -C {{percorso/del/file}}`
