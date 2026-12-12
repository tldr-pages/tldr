# runc

> Create and run containers from OCI bundles.
> A bundle is a directory containing a `config.json` file and a root filesystem.
> More information: <https://manned.org/runc>.

- Generate a starter `config.json` in the current directory:

`runc spec`

- Create and run a container from a specific bundle directory:

`sudo runc run {{[-b|--bundle]}} {{path/to/bundle}} {{container_id}}`

- Create a container without starting it (set `terminal` to `false` in `config.json` first):

`sudo runc create {{[-b|--bundle]}} {{path/to/bundle}} {{container_id}}`

- Start a container created with `runc create`:

`sudo runc start {{container_id}}`

- List containers and their status:

`sudo runc list`

- Start an interactive shell inside a running container:

`sudo runc exec {{[-t|--tty]}} {{container_id}} {{sh}}`

- Send a signal by name or number to the container's init process (default: `SIGTERM`):

`sudo runc kill {{container_id}} {{signal}}`

- Delete a container, killing it with `SIGKILL` first if it is still running:

`sudo runc delete {{[-f|--force]}} {{container_id}}`
