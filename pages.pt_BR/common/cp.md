# cp

> Copia arquivos e diretórios.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html>.

- Copia um arquivo para outro local:

`cp {{caminho/para/arquivo_de_origem}} {{caminho/para/arquivo_de_destino}}`

- Copia um arquivo para outro diretório, mantendo o nome do arquivo:

`cp {{caminho/para/arquivo_de_origem}} {{caminho/para/diretorio_pai_de_destino}}`

- Copia recursivamente o conteúdo de um diretório para outro local (se o destino existir, o diretório é copiado para dentro dele):

`cp {{[-r|--recursive]}} {{caminho/para/diretorio_de_origem}} {{caminho/para/diretorio_de_destino}}`

- Copia um diretório recursivamente, em modo verboso (mostra os arquivos conforme são copiados), preservando permissões, datas e links simbólicos:

`cp {{[-vra|--verbose --recursive --archive]}} {{caminho/para/diretorio_de_origem}} {{caminho/para/diretorio_de_destino}}`

- Copia vários arquivos de uma só vez para um diretório:

`cp {{[-t|--target-directory]}} {{caminho/para/diretorio_de_destino}} {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Copia todos os arquivos com uma extensão específica para outro local, em modo interativo (pergunta ao usuário antes de sobrescrever):

`cp {{[-i|--interactive]}} {{*.ext}} {{caminho/para/diretorio_de_destino}}`

- Segue links simbólicos antes de copiar:

`cp {{[-L|--dereference]}} {{link}} {{caminho/para/diretorio_de_destino}}`

- Usa o caminho completo dos arquivos de origem informado na linha de comando, criando os diretórios intermediários que faltarem ao copiar:

`cp --parents {{origem/caminho/para/arquivo}} {{caminho/para/diretorio_de_destino}}`
