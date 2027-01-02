# podman start

> Start one or more created or stopped containers.
> More information: <https://docs.podman.io/en/latest/markdown/podman-start.1.html>.

- Start one or more containers:

`podman start {{container_name1 container_name2 ...}}`

- Start a container, attaching `stdout` and `stderr`:

`podman start {{[-a|--attach]}} {{container_name}}`

- Start a container created with `--interactive` and attach to its input and output:

`podman start {{[-ai|--attach --interactive]}} {{container_name}}`

- Start the most recently created container (local Podman only):

`podman start {{[-l|--latest]}}`

- Start all containers:

`podman start --all`

- Start containers whose names match a `regex`:

`podman start {{[-f|--filter]}} "name={{regex}}"`
