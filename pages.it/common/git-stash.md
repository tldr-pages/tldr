# git stash

> Salva in un'area temporanea (stash) modifiche Git locali.
> Maggiori informazioni: <https://git-scm.com/docs/git-stash>.

- Salva nello stash le modifiche correnti non committate:

`git stash`

- Salva nello stash le modifiche correnti, inclusi i file nuovi e non tracciati:

`git stash {{[-u|--include-untracked]}}`

- Seleziona in modo interattivo le parti di file modificati da salvare nello stash:

`git stash {{[-p|--patch]}}`

- Elenca tutti gli stash:

`git stash list`

- Mostra come patch le modifiche tra lo stash e il commit da cui è stato creato:

`git stash show {{[-p|--patch]}}`

- Applica uno stash e rimuovilo dalla lista se l'applicazione non causa conflitti:

`git stash pop`

- Elimina l'ultimo stash:

`git stash drop`

- Elimina tutti gli stash:

`git stash clear`
