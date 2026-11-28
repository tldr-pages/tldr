# git merge

> Mescla branches.
> Mais informações: <https://git-scm.com/docs/git-merge>.

- Mescla branches na branch atual:

`git merge {{nome_da_branch1 nome_da_branch2 ...}}`

- Edita a mensagem de merge:

`git merge {{[-e|--edit]}} {{nome_da_branch}}`

- Mescla uma branch e cria um commit de merge:

`git merge --no-ff {{nome_da_branch}}`

- Prepara o resultado da mesclagem de uma branch sem criar um commit:

`git merge --squash {{nome_da_branch}}`

- Aborta um merge em caso de conflitos:

`git merge --abort`

- Mescla usando uma estratégia específica:

`git merge {{[-s|--strategy]}} {{estrategia}} {{[-X|--strategy-option]}} {{opcao_da_estrategia}} {{nome_da_branch}}`
