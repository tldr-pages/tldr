# git rev-list

> Elenca le revisioni (commit) in ordine cronologico inverso.
> Maggiori informazioni: <https://git-scm.com/docs/git-rev-list>.

- Mostra tutti i commit del ramo corrente:

`git rev-list HEAD`

- Mostra l'ultimo commit che ha modificato (aggiunto/modificato/rimosso) uno specifico file sul ramo corrente:

`git rev-list {{[-n|--max-count]}} 1 HEAD -- {{percorso/del/file}}`

- Mostra i commit più recenti di una certa data, su uno specifico ramo:

`git rev-list --since "{{2019-12-01 00:00:00}}" {{nome_ramo}}`

- Mostra tutti i commit di unione (merge commit) associati a uno specifico commit:

`git rev-list --merges {{commit}}`

- Mostra il numero di commit successivi a uno specifico tag:

`git rev-list {{nome_tag}}..HEAD --count`
