# git switch

> Alterna entre branches do Git. Requer o Git na versão 2.23 ou superior.
> Veja também: `git checkout`.
> Mais informações: <https://git-scm.com/docs/git-switch>.

- Muda para uma branch existente:

`git switch {{nome_da_branch}}`

- Cria uma nova branch e muda para ela:

`git switch {{[-c|--create]}} {{nome_da_branch}}`

- Cria uma nova branch a partir de um commit existente e muda para ela:

`git switch {{[-c|--create]}} {{nome_da_branch}} {{commit}}`

- Muda para a branch anterior:

`git switch -`

- Muda para uma branch e atualiza todos os submódulos para corresponderem a ela:

`git switch --recurse-submodules {{nome_da_branch}}`

- Muda para uma branch e mescla automaticamente nela a branch atual e quaisquer alterações ainda não commitadas:

`git switch {{[-m|--merge]}} {{nome_da_branch}}`

- Muda para uma tag ou um commit:

`git switch {{[-d|--detach]}} {{tag|commit}}`

- Muda para uma branch de outro remote:

`git switch {{[-t|--track]}} {{nome_do_remote}}/{{nome_da_branch}}`
