# migrate create

> Create timestamped or sequential up/down database migration files.
> More information: <https://github.com/golang-migrate/migrate/blob/master/cmd/migrate/README.md>.

- Create timestamped migration files with the `.sql` extension in a directory:

`migrate create -ext sql -dir {{path/to/migrations}} {{migration_name}}`

- Create sequential migration files with six-digit version numbers:

`migrate create -seq -digits 6 -ext sql -dir {{path/to/migrations}} {{migration_name}}`
