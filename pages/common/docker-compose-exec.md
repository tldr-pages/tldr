# docker compose exec

> Execute a command in a running Docker Compose service container.
> See also: `docker exec`.
> More information: <https://docs.docker.com/reference/cli/docker/compose/exec/>.

- Execute a command in a running service container:

`docker compose exec {{service}} {{command}}`

- Open an interactive shell in a service container:

`docker compose exec {{service}} {{sh}}`

- Execute a command as a specific user:

`docker compose exec {{[-u|--user]}} {{user}} {{service}} {{command}}`

- Execute a command in a specific working directory:

`docker compose exec {{[-w|--workdir]}} {{path/to/directory}} {{service}} {{command}}`

- Execute a command with an environment variable set:

`docker compose exec {{[-e|--env]}} {{variable}}={{value}} {{service}} {{command}}`

- Execute a command in a specific replica of a scaled service:

`docker compose exec --index {{replica_number}} {{service}} {{command}}`
