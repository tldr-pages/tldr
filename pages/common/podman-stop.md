# podman stop

> Stop one or more running containers.
> See also: `podman start`, `podman kill`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-stop.1.html>.

- Stop one or more containers:

`podman stop {{container_name1 container_name2 ...}}`

- Stop a container, waiting a specific number of seconds before forcibly killing it:

`podman stop {{[-t|--time]}} {{seconds}} {{container_name}}`

- Stop the most recently created container (local Podman only):

`podman stop {{[-l|--latest]}}`

- Stop all running containers:

`podman stop {{[-a|--all]}}`

- Stop a container without failing if it does not exist:

`podman stop {{[-i|--ignore]}} {{container_name}}`

- Stop containers whose names match a `regex`:

`podman stop {{[-f|--filter]}} "name={{regex}}"`
