# litecli

> CLI for SQLite databases with auto-completion and syntax highlighting.
> More information: <https://github.com/dbcli/litecli>.

- Open a SQLite database file:

`litecli {{path/to/database.sqlite3}}`

- Open an in-memory database:

`litecli :memory:`

- Run a query against a database and exit:

`litecli -e "SELECT * FROM {{table}}" {{path/to/database.sqlite3}}`

- Display batch output in table format:

`litecli --table -e "SELECT * FROM {{table}}" {{path/to/database.sqlite3}}`

- Display batch output as CSV:

`litecli --csv -e "SELECT * FROM {{table}}" {{path/to/database.sqlite3}}`

- Log every query and its results to a file:

`litecli --logfile {{path/to/queries.log}} {{path/to/database.sqlite3}}`

- Warn before running a destructive query:

`litecli --warn {{path/to/database.sqlite3}}`
