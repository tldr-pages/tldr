# archinstall

> Instalador do Arch Linux guiado com uma torção.
> Mais informações: <https://archinstall.archlinux.page/installing/guided.html>.

- Inicia o instalador interativo:

`archinstall`

- Simula uma instalação, passando pelo instalador interativo e gerando um arquivo de configuração, sem instalar:

`archinstall --dry-run`

- Ativa opções avançadas:

`archinstall --advanced`

- Instala utilizando os arquivos de configuração predefinidos:

`archinstall --config {{caminho/para/configurações.json}} --creds {{caminho/para/credenciais.json}}`

- Instala utilizando arquivos de configuração a partir de um servidor remoto:

`archinstall --config-url {{https://exemplo.com/configurações.json}} --creds-url {{https://exemplo.com/credenciais.json}}`

- Instala utilizando um script predefinido:

`archinstall --script {{minimal|only_hd}}`
