# migrate up

> Apply up database migrations.
> More information: <https://github.com/golang-migrate/migrate/blob/master/cmd/migrate/README.md>.

- Apply all available up migrations:

`migrate -source {{file://path/to/migrations}} -database {{driver://username:password@host:port/database}} up`

- Apply the next two up migrations:

`migrate -source {{file://path/to/migrations}} -database {{driver://username:password@host:port/database}} up 2`
