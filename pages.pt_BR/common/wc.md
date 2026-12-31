# wc

> Conta linhas, palavras e bytes.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html>.

- Conta todas as linhas de um arquivo:

`wc {{[-l|--lines]}} {{caminho/para/arquivo}}`

- Conta todas as palavras de um arquivo:

`wc {{[-w|--words]}} {{caminho/para/arquivo}}`

- Conta todos os bytes de um arquivo:

`wc {{[-c|--bytes]}} {{caminho/para/arquivo}}`

- Conta todos os caracteres de um arquivo (levando em conta caracteres multibyte):

`wc {{[-m|--chars]}} {{caminho/para/arquivo}}`

- Conta todas as linhas, palavras e bytes recebidos pelo `stdin`:

`{{find .}} | wc`

- Conta o comprimento da linha mais longa, em número de caracteres:

`wc {{[-L|--max-line-length]}} {{caminho/para/arquivo}}`
