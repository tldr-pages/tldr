# cat

> Imprime e concatena arquivos.
> Veja também: `bat`.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html>.

- Imprime o conteúdo de um arquivo na `stdout`:

`cat {{caminho/para/arquivo}}`

- Concatena vários arquivos em um arquivo de saída:

`cat {{caminho/para/arquivo1 caminho/para/arquivo2 ...}} >{{caminho/para/arquivo_de_saída}}`

- Anexa vários arquivos a um arquivo de saída:

`cat {{caminho/para/arquivo1 caminho/para/arquivo2 ...}} >>{{caminho/para/arquivo_de_saída}}`

- Escreve em um arquivo interativamente:

`cat >{{caminho/para/arquivo}}`

- [n]umera todas as linhas de saída:

`cat {{[-n|--number]}} {{caminho/para/arquivo}}`

- Exibe todos os caracteres, inclusive tabs, quebras de linha e caracteres não imprimíveis:

`cat {{[-A|--show-all]}} {{caminho/para/arquivo}}`

- Omite linhas em branco sequenciais:

`cat {{[-s|--squeeze-blank]}} {{caminho/para/arquivo}}`

- Manda conteúdo de um arquivo para um programa através da `stdin`:

`cat {{caminho/para/arquivo}} | {{programa}}`
