# git status

> Mostra as alterações nos arquivos em um repositório Git.
> Lista os arquivos alterados, adicionados e excluídos em comparação com o commit atualmente em checkout.
> Mais informações: <https://git-scm.com/docs/git-status>.

- Mostra arquivos não rastreados e alterados que ainda não foram adicionados para commit:

`git status`

- Mostra a saída em formato curto:

`git status {{[-s|--short]}}`

- Mostra a saída em formato curto junto com as informações da branch:

`git status {{[-sb|--short --branch]}}`

- Mostra as alterações nos arquivos preparados (como `git diff --cached`):

`git status {{[-v|--verbose]}}`

- Mostra as alterações em todos os arquivos rastreados (como `git diff HEAD`):

`git status {{[-vv|--verbose --verbose]}}`

- Mostra o número de entradas atualmente guardadas no stash:

`git status --show-stash`

- Não mostra arquivos não rastreados na saída:

`git status {{[-uno|--untracked-files=no]}}`
