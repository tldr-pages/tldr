# psql

> Cliente do PostgreSQL.
> Mais informações: <https://www.postgresql.org/docs/current/app-psql.html>.

- Conecta ao banco de dados. Por padrão, conecta pelo socket local na porta 5432, com o usuário logado no momento:

`psql {{nome_do_banco_de_dados}}`

- Conecta ao banco de dados em um host e porta específicos, com um usuário específico, sem pedir senha:

`psql {{[-h|--host]}} {{host}} {{[-p|--port]}} {{porta}} {{[-U|--username]}} {{usuario}} {{nome_do_banco_de_dados}}`

- Conecta ao banco de dados, pedindo a senha do usuário:

`psql {{[-h|--host]}} {{host}} {{[-p|--port]}} {{porta}} {{[-U|--username]}} {{usuario}} {{[-W|--password]}} {{nome_do_banco_de_dados}}`

- Executa uma única consulta SQL ou comando do PostgreSQL no banco de dados (útil em scripts de shell):

`psql {{[-c|--command]}} '{{consulta}}' {{nome_do_banco_de_dados}}`

- Executa os comandos de um arquivo no banco de dados:

`psql {{nome_do_banco_de_dados}} {{[-f|--file]}} {{caminho/para/arquivo.sql}}`
