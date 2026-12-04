# git commit

> Faz um commit dos arquivos no repositório.
> Mais informações: <https://git-scm.com/docs/git-commit>.

- Abre um editor para escrever a mensagem e faz um commit dos arquivos preparados no repositório:

`git commit`

- Faz um commit dos arquivos preparados no repositório com a mensagem especificada:

`git commit {{[-m|--message]}} "{{mensagem}}"`

- Faz um commit dos arquivos preparados com uma mensagem lida de um arquivo:

`git commit {{[-F|--file]}} {{caminho/para/arquivo_de_mensagem_do_commit}}`

- Prepara automaticamente todos os arquivos modificados e excluídos e faz o commit:

`git commit {{[-a|--all]}} {{[-m|--message]}} "{{mensagem}}"`

- Faz um commit dos arquivos preparados e os assina com a chave GPG especificada (ou com a definida no arquivo de configuração, se nenhum `id_da_chave` for especificado):

`git commit {{[-S|--gpg-sign=]}}{{id_da_chave}} {{[-m|--message]}} "{{mensagem}}"`

- Atualiza o último commit com as alterações atualmente preparadas (o que altera o hash do commit) e abre um editor para alterar a mensagem:

`git commit --amend`

- Faz um commit apenas de arquivos específicos (já preparados):

`git commit {{caminho/para/arquivo1 caminho/para/arquivo2 ...}}`

- Cria um commit com a mensagem e a descrição especificadas:

`git commit {{[-m|--message]}} "{{mensagem}}" {{[-m|--message]}} "{{descricao}}"`
