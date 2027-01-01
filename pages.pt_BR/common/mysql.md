# mysql

> A ferramenta de linha de comando do MySQL.
> Mais informações: <https://manned.org/mysql>.

- Conecta a um banco de dados:

`mysql {{nome_do_banco_de_dados}}`

- Conecta a um banco de dados (será solicitada a senha de acesso do usuário):

`mysql {{[-u|--user]}} {{usuário}} {{[-p|--password]}} {{nome_do_banco_de_dados}}`

- Conecta a um banco de dados disponível em um endereço específico:

`mysql {{[-h|--host]}} {{endereco_do_banco_de_dados}} {{nome_do_banco_de_dados}}`

- Conecta a um banco de dados utilizando um socket Unix:

`mysql {{[-S|--socket]}} {{caminho/para/socket.sock}}`

- Executa todos os comandos de um arquivo SQL em um banco de dados:

`mysql {{[-e|--execute]}} "source {{nome_do_arquivo.sql}}" {{nome_do_banco_de_dados}}`
