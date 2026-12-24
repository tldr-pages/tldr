# git stash

> Guarda alterações locais do Git em uma área temporária.
> Mais informações: <https://git-scm.com/docs/git-stash>.

- Guarda no stash as alterações atuais que ainda não foram commitadas:

`git stash`

- Guarda no stash as alterações atuais, incluindo arquivos novos não rastreados:

`git stash {{[-u|--include-untracked]}}`

- Seleciona interativamente partes dos arquivos alterados para guardar no stash:

`git stash {{[-p|--patch]}}`

- Lista todos os stashes:

`git stash list`

- Mostra, como um patch, as alterações entre o stash e o commit de quando a entrada do stash foi criada:

`git stash show {{[-p|--patch]}}`

- Aplica um stash e o remove da lista de stashes, caso a aplicação não cause conflitos:

`git stash pop`

- Exclui o stash mais recente:

`git stash drop`

- Exclui todos os stashes:

`git stash clear`
