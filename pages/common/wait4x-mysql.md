# wait4x mysql

> Wait for a MySQL server to become ready.
> More information: <https://github.com/wait4x/wait4x#mysql>.

- Wait for a MySQL server over TCP:

`wait4x mysql '{{user:password@tcp(localhost:3306)/mydb?tls=skip-verify}}'`

- Wait for a MySQL server over a Unix socket:

`wait4x mysql '{{user:password@unix(/var/run/mysqld/mysqld.sock)/mydb}}'`

- Wait for a table to exist:

`wait4x mysql '{{user:password@tcp(localhost:3306)/mydb}}' --expect-table {{users}}`

- Wait with a custom timeout and check interval:

`wait4x mysql '{{user:password@tcp(localhost:3306)/mydb}}' --timeout {{30s}} --interval {{2s}}`
