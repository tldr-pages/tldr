# sort

> Ordena as linhas de arquivos de texto.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html>.

- Ordena um arquivo em ordem crescente:

`sort {{caminho/para/arquivo}}`

- Ordena um arquivo em ordem decrescente:

`sort {{[-r|--reverse]}} {{caminho/para/arquivo}}`

- Ordena um arquivo sem diferenciar maiúsculas de minúsculas:

`sort {{[-f|--ignore-case]}} {{caminho/para/arquivo}}`

- Ordena um arquivo usando ordem numérica em vez de alfabética:

`sort {{[-n|--numeric-sort]}} {{caminho/para/arquivo}}`

- Ordena o `/etc/passwd` numericamente a partir do 3º campo de cada linha, usando `:` como separador de campos:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3n /etc/passwd`

- Ordena o `/etc/passwd` numericamente pelo 3º campo e, quando os valores do 3º campo forem iguais, ordena pelo 4º campo como números com expoentes:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3,3n {{[-k|--key]}} 4,4g /etc/passwd`

- Ordena um arquivo mantendo apenas as linhas únicas:

`sort {{[-u|--unique]}} {{caminho/para/arquivo}}`

- Ordena um arquivo, gravando o resultado no arquivo de saída especificado (pode ser usado para ordenar o próprio arquivo de entrada, sobrescrevendo-o):

`sort {{[-o|--output]}} {{caminho/para/arquivo_de_saida}} {{caminho/para/arquivo_de_entrada}}`
