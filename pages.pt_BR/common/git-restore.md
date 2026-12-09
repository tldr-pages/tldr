# git restore

> Restaura arquivos da árvore de trabalho. Requer o Git na versão 2.23 ou superior.
> Veja também: `git checkout`, `git reset`.
> Mais informações: <https://git-scm.com/docs/git-restore>.

- Restaura um arquivo não preparado para a versão preparada:

`git restore {{caminho/para/arquivo}}`

- Restaura um arquivo não preparado para a versão de um commit específico:

`git restore {{[-s|--source]}} {{commit}} {{caminho/para/arquivo}}`

- Descarta todas as alterações não preparadas em arquivos rastreados:

`git restore :/`

- Remove um arquivo da área de preparação:

`git restore {{[-S|--staged]}} {{caminho/para/arquivo}}`

- Remove todos os arquivos da área de preparação:

`git restore {{[-S|--staged]}} :/`

- Descarta todas as alterações nos arquivos, tanto as preparadas quanto as não preparadas:

`git restore {{[-W|--worktree]}} {{[-S|--staged]}} :/`

- Seleciona interativamente trechos dos arquivos para restaurar:

`git restore {{[-p|--patch]}}`
