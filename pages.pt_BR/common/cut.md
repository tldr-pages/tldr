# cut

> Recorta campos do `stdin` ou de arquivos.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html>.

- Imprime o quinto caractere de cada linha:

`{{comando}} | cut {{[-c|--characters]}} 5`

- Imprime do quinto ao décimo caractere de cada linha do arquivo especificado:

`cut {{[-c|--characters]}} 5-10 {{caminho/para/arquivo}}`

- Divide cada linha de um arquivo em campos usando um delimitador e imprime os campos dois e seis (o delimitador padrão é `TAB`):

`cut {{[-f|--fields]}} 2,6 {{caminho/para/arquivo}}`

- Divide cada linha usando o delimitador especificado e imprime tudo a partir do segundo campo:

`{{comando}} | cut {{[-d|--delimiter]}} "{{delimitador}}" {{[-f|--fields]}} 2-`

- Usa o espaço como delimitador e imprime apenas os 3 primeiros campos:

`{{comando}} | cut {{[-d|--delimiter]}} " " {{[-f|--fields]}} -3`

- Imprime apenas as linhas que contêm o delimitador:

`{{comando}} | cut {{[-d|--delimiter]}} "{{:}}" {{[-f|--fields]}} {{1}} {{[-s|--only-delimited]}}`

- Imprime campos específicos de linhas terminadas em `NUL` em vez de quebras de linha:

`{{find . -print0}} | cut {{[-z|--zero-terminated]}} {{[-d|--delimiter]}} "{{/}}" {{[-f|--fields]}} {{2}}`
