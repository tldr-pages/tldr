# pg_dump

> Extrai um banco de dados PostgreSQL para um arquivo de script ou outro tipo de arquivo de backup.
> Mais informações: <https://www.postgresql.org/docs/current/app-pgdump.html>.

- Exporta o banco de dados para um arquivo de script SQL:

`pg_dump {{nome_do_banco_de_dados}} >{{arquivo_de_saida.sql}}`

- Exporta o banco de dados para um arquivo de script SQL, usando um usuário específico:

`pg_dump {{[-U|--username]}} {{usuario}} {{nome_do_banco_de_dados}} >{{arquivo_de_saida.sql}}`

- Exporta o banco de dados para um arquivo de script SQL, usando um host e uma porta específicos:

`pg_dump {{[-h|--host]}} {{host}} {{[-p|--port]}} {{porta}} {{nome_do_banco_de_dados}} >{{arquivo_de_saida.sql}}`

- Exporta o banco de dados para um arquivo no formato personalizado (custom):

`pg_dump {{[-F|--format]}} {{[c|custom]}} {{nome_do_banco_de_dados}} >{{arquivo_de_saida.dump}}`

- Exporta apenas os dados do banco de dados para um arquivo de script SQL:

`pg_dump {{[-a|--data-only]}} {{nome_do_banco_de_dados}} >{{caminho/para/arquivo_de_saida.sql}}`

- Exporta apenas o esquema (definições de dados) para um arquivo de script SQL:

`pg_dump {{[-s|--schema-only]}} {{nome_do_banco_de_dados}} >{{caminho/para/arquivo_de_saida.sql}}`
