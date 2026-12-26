# git submodule

> Ispeziona, aggiorna e gestisci moduli secondari (submodule).
> Maggiori informazioni: <https://git-scm.com/docs/git-submodule>.

- Mostra i moduli secondari esistenti e il commit estratto per ciascuno:

`git submodule`

- Installa i moduli secondari di un repository (elencati in `.gitmodules`):

`git submodule update --init --recursive`

- Aggiungi un repository Git come modulo secondario di quello corrente:

`git submodule add {{url_repository}}`

- Aggiungi un repository Git come modulo secondario di quello corrente, in una directory specifica:

`git submodule add {{url_repository}} {{percorso/della/directory}}`

- Aggiorna i moduli secondari al loro commit più recente:

`git submodule update --remote`

- Modifica l'URL di un modulo secondario:

`git submodule set-url {{percorso/del/modulo_secondario}} {{nuovo_url}}`

- Annulla la registrazione di un modulo secondario (ad esempio prima di rimuoverlo dal repository con `git rm`):

`git submodule deinit {{percorso/del/modulo_secondario}}`
