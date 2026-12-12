# git bisect

> Usa la ricerca binaria per trovare il commit che ha introdotto un bug.
> Git salta automaticamente avanti e indietro nel grafo dei commit per restringere progressivamente il campo fino al commit colpevole.
> Maggiori informazioni: <https://git-scm.com/docs/git-bisect>.

- Avvia una ricerca su un intervallo di commit definito da un commit "cattivo" contenente il bug e da un commit "buono" privo del bug (solitamente più vecchio):

`git bisect start {{commit_cattivo}} {{commit_buono}}`

- Contrassegna ogni commit selezionato da `git bisect` come "bad" (cattivo) o "good" (buono) dopo averlo testato:

`git bisect {{good|bad}}`

- Termina la sessione di ricerca e torna al ramo precedente:

`git bisect reset`

- Salta un commit durante la ricerca (ad esempio uno che fallisce i test per un motivo diverso):

`git bisect skip`

- Avvia una ricerca considerando solo i commit che modificano un file o una directory specifici:

`git bisect start {{commit_cattivo}} {{commit_buono}} -- {{percorso/del/file_o_directory}}`

- Automatizza la ricerca usando uno script di test che termina (`exit`) con 0 per "good" e diverso da 0 per "bad":

`git bisect run {{percorso/dello/script_di_test}} {{argomenti_opzionali_dello_script}}`

- Mostra un registro delle operazioni effettuate finora:

`git bisect log`

- Mostra i commit candidati ancora da verificare:

`git bisect visualize`
