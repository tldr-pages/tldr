# tail

> Exibe a parte final de um arquivo.
> Veja também: `head`.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html>.

- Mostra as últimas 10 linhas de um arquivo:

`tail {{caminho/para/arquivo}}`

- Mostra as últimas 10 linhas de vários arquivos:

`tail {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Mostra as últimas 5 linhas de um arquivo:

`tail {{[-5|--lines 5]}} {{caminho/para/arquivo}}`

- Exibe um arquivo a partir de um número de linha específico:

`tail {{[-n|--lines]}} +{{quantidade}} {{caminho/para/arquivo}}`

- Exibe uma quantidade específica de bytes a partir do final de um arquivo:

`tail {{[-c|--bytes]}} {{quantidade}} {{caminho/para/arquivo}}`

- Exibe as últimas linhas de um arquivo e continua lendo até pressionar `<Ctrl c>`:

`tail {{[-f|--follow]}} {{caminho/para/arquivo}}`

- Continua lendo o arquivo até `<Ctrl c>`, mesmo que ele fique inacessível:

`tail {{[-F|--retry --follow]}} {{caminho/para/arquivo}}`

- Mostra as últimas `quantidade` linhas de um arquivo e atualiza a cada `segundos` segundos:

`tail {{[-n|--lines]}} {{quantidade}} {{[-s|--sleep-interval]}} {{segundos}} {{[-f|--follow]}} {{caminho/para/arquivo}}`
