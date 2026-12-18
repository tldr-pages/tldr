# migrate down

> Roll back database migrations.
> More information: <https://github.com/golang-migrate/migrate/blob/master/cmd/migrate/README.md>.

- Roll back the most recent migration:

`migrate -source {{file://path/to/migrations}} -database {{driver://username:password@host:port/database}} down`

- Roll back the most recent two migrations:

`migrate -source {{file://path/to/migrations}} -database {{driver://username:password@host:port/database}} down 2`

- Roll back all migrations:

`migrate -source {{file://path/to/migrations}} -database {{driver://username:password@host:port/database}} down -all`
