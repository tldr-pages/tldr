# git status

> Mostra le modifiche ai file in un repository Git.
> Elenca i file modificati, aggiunti e cancellati rispetto al commit corrente.
> Maggiori informazioni: <https://git-scm.com/docs/git-status>.

- Mostra i file non tracciati e quelli modificati non ancora aggiunti per il commit:

`git status`

- Mostra l'output in formato ridotto:

`git status {{[-s|--short]}}`

- Mostra l'output in formato ridotto insieme alle informazioni sul ramo:

`git status {{[-sb|--short --branch]}}`

- Mostra le modifiche nei file nell'area di stage (come `git diff --cached`):

`git status {{[-v|--verbose]}}`

- Mostra le modifiche in tutti i file tracciati (come `git diff HEAD`):

`git status {{[-vv|--verbose --verbose]}}`

- Mostra il numero di voci attualmente nello stash:

`git status --show-stash`

- Nascondi i file non tracciati dall'output:

`git status {{[-uno|--untracked-files=no]}}`
