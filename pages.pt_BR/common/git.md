# git

> Sistema de controle de versão distribuído.
> Alguns subcomandos como `commit`, `add`, `branch`, `switch`, `push` etc. têm sua própria documentação de uso.
> Mais informações: <https://git-scm.com/docs/git>.

- Cria um repositório Git vazio:

`git init`

- Clona um repositório Git remoto da internet:

`git clone {{https://example.com/repo.git}}`

- Mostra o status do repositório local:

`git status`

- Prepara todas as alterações para um commit:

`git add {{[-A|--all]}}`

- Faz um commit das alterações no histórico de versões:

`git commit {{[-m|--message]}} {{texto_da_mensagem}}`

- Envia os commits locais para um repositório remoto:

`git push`

- Baixa as alterações feitas em um remote:

`git pull`

- Restaura tudo para o estado do último commit:

`git reset --hard; git clean {{[-f|--force]}}`
