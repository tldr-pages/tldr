# wait4x postgresql

> Wait for a PostgreSQL server to become ready.
> More information: <https://github.com/wait4x/wait4x#postgresql>.

- Wait for a PostgreSQL server using a DSN:

`wait4x postgresql '{{postgres://user:password@localhost:5432/mydb?sslmode=disable}}'`

- Wait for a table to exist:

`wait4x postgresql '{{postgres://user:password@localhost:5432/mydb?sslmode=disable}}' --expect-table {{users}}`

- Wait for a PostgreSQL server over a Unix socket:

`wait4x postgresql '{{postgres://user:password@/mydb?host=/var/run/postgresql}}'`

- Wait with a custom timeout and check interval:

`wait4x postgresql '{{postgres://user:password@localhost:5432/mydb?sslmode=disable}}' --timeout {{30s}} --interval {{2s}}`
