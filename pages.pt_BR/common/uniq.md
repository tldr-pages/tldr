# uniq

> Mostra as linhas únicas de uma entrada ou de um arquivo.
> Como ele não detecta linhas repetidas a menos que sejam adjacentes, é preciso ordená-las primeiro.
> Veja também: `sort`.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/uniq-invocation.html>.

- Mostra cada linha uma única vez:

`sort {{caminho/para/arquivo}} | uniq`

- Mostra apenas as linhas que não se repetem:

`sort {{caminho/para/arquivo}} | uniq {{[-u|--unique]}}`

- Mostra apenas as linhas duplicadas:

`sort {{caminho/para/arquivo}} | uniq {{[-d|--repeated]}}`

- Mostra cada linha uma única vez, sem diferenciar maiúsculas de minúsculas:

`sort {{caminho/para/arquivo}} | uniq {{[-i|--ignore-case]}}`

- Mostra o número de ocorrências de cada linha junto com a linha:

`sort {{caminho/para/arquivo}} | uniq {{[-c|--count]}}`

- Mostra o número de ocorrências de cada linha, ordenando da mais frequente para a menos frequente:

`sort {{caminho/para/arquivo}} | uniq {{[-c|--count]}} | sort {{[-nr|--numeric-sort --reverse]}}`

- Compara apenas os 10 primeiros caracteres de cada linha para verificar se ela é única:

`sort {{caminho/para/arquivo}} | uniq {{[-w|--check-chars]}} 10`

- Compara o texto depois dos 5 primeiros caracteres de cada linha para verificar se ela é única:

`sort {{caminho/para/arquivo}} | uniq {{[-s|--skip-chars]}} 5`
