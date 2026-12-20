# migrate

> Database migration CLI.
> More information: <https://github.com/golang-migrate/migrate/blob/master/cmd/migrate/README.md>.

- Create a new sequential migration pair (`.up` and `.down` files) in a directory:

`migrate create -ext {{sql}} -dir {{path/to/migrations}} -seq {{migration_name}}`

- Apply all pending migrations:

`migrate -path {{path/to/migrations}} -database {{database_url}} up`

- Apply the next N migrations:

`migrate -path {{path/to/migrations}} -database {{database_url}} up {{n}}`

- Revert the last N migrations:

`migrate -path {{path/to/migrations}} -database {{database_url}} down {{n}}`

- Revert all migrations:

`migrate -path {{path/to/migrations}} -database {{database_url}} down -all`

- Migrate to a specific version:

`migrate -path {{path/to/migrations}} -database {{database_url}} goto {{version}}`

- Show the current migration version:

`migrate -path {{path/to/migrations}} -database {{database_url}} version`

- Set the version without running any migration (e.g., to fix a dirty state):

`migrate -path {{path/to/migrations}} -database {{database_url}} force {{version}}`