# git fetch

> Baixa objetos e referências de um repositório remoto.
> Mais informações: <https://git-scm.com/docs/git-fetch>.

- Baixa as alterações mais recentes do repositório remoto upstream padrão (se definido):

`git fetch`

- Baixa novas branches de um repositório remoto upstream específico:

`git fetch {{nome_do_remote}}`

- Baixa as alterações mais recentes de todos os repositórios remotos upstream:

`git fetch --all`

- Baixa também as tags do repositório remoto upstream:

`git fetch {{[-t|--tags]}}`

- Exclui as referências locais a branches remotas que foram excluídas no upstream:

`git fetch {{[-p|--prune]}}`

- Aprofunda a branch rasa (shallow) atual em 2 commits:

`git fetch --deepen 2`

- Atualiza a branch `main` sem mudar para ela (equivalente a `git pull`):

`git fetch {{origin}} main:main`
