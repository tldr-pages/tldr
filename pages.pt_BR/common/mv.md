# mv

> Move ou renomeia arquivos e diretórios.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/mv-invocation.html>.

- Renomeia um arquivo ou diretório quando o destino não é um diretório existente:

`mv {{caminho/para/origem}} {{caminho/para/destino}}`

- Move um arquivo ou diretório para dentro de um diretório existente:

`mv {{caminho/para/origem}} {{caminho/para/diretorio_existente}}`

- Move vários arquivos para dentro de um diretório existente, mantendo os nomes dos arquivos:

`mv {{caminho/para/origem1 caminho/para/origem2 ...}} {{caminho/para/diretorio_existente}}`

- Não pede confirmação antes de sobrescrever arquivos existentes:

`mv {{[-f|--force]}} {{caminho/para/origem}} {{caminho/para/destino}}`

- Pede confirmação de forma interativa antes de sobrescrever arquivos existentes, independentemente das permissões dos arquivos:

`mv {{[-i|--interactive]}} {{caminho/para/origem}} {{caminho/para/destino}}`

- Não sobrescreve arquivos existentes no destino:

`mv {{[-n|--no-clobber]}} {{caminho/para/origem}} {{caminho/para/destino}}`

- Move arquivos em modo verboso, mostrando os arquivos depois de movidos:

`mv {{[-v|--verbose]}} {{caminho/para/origem}} {{caminho/para/destino}}`

- Especifica o diretório de destino para poder usar ferramentas externas que reúnem os arquivos a serem movidos:

`{{find /var/log -type f -name '*.log' -print0}} | {{xargs -0}} mv {{[-t|--target-directory]}} {{caminho/para/diretorio_de_destino}}`
