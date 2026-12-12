# git pull

> Obtém uma branch de um repositório remoto e a mescla ao repositório local.
> Mais informações: <https://git-scm.com/docs/git-pull>.

- Baixa as alterações do repositório remoto padrão e as mescla:

`git pull`

- Baixa as alterações do repositório remoto padrão e reaplica os commits locais sobre elas (rebase):

`git pull {{[-r|--rebase]}}`

- Baixa as alterações de um repositório remoto específico:

`git pull {{nome_do_remote}}`

- Baixa as alterações de uma branch de um repositório remoto específico e as mescla no `HEAD`:

`git pull {{nome_do_remote}} {{nome_da_branch}}`
