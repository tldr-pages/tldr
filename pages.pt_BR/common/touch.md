# touch

> Cria arquivos e define datas de acesso/modificação.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/touch-invocation.html>.

- Cria os arquivos especificados ou atualiza suas datas, caso já existam:

`touch {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Define a data de [a]cesso ou de [m]odificação do arquivo como a atual e não cria o arquivo se ele não existir:

`touch {{[-c|--no-create]}} {{-a|-m}} {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Define a data ([t]ime) do arquivo para um valor específico e não cria o arquivo se ele não existir:

`touch {{[-c|--no-create]}} -t {{YYYYMMDDHHMM.SS}} {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Define a data dos arquivos igual à de um arquivo de referência e não cria o arquivo se ele não existir:

`touch {{[-c|--no-create]}} {{[-r|--reference]}} {{caminho/para/arquivo_de_referencia}} {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Define a data interpretando uma string:

`touch {{[-d|--date]}} "{{last year|5 hours|next thursday|nov 14|...}}" {{caminho/para/arquivo}}`

- Cria vários arquivos com um número crescente:

`touch {{caminho/para/arquivo{1..10}}}`

- Cria vários arquivos com um intervalo de letras:

`touch {{caminho/para/arquivo{a..z}}}`
