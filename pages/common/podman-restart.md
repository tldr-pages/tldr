# podman restart

> Restart running containers or start stopped ones.
> See also: `podman stop`, `podman start`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-restart.1.html>.

- Restart one or more containers:

`podman restart {{container_name1 container_name2 ...}}`

- Restart a container, waiting a specific number of seconds before forcibly killing it:

`podman restart {{[-t|--time]}} {{seconds}} {{container_name}}`

- Restart the most recently created container (local Podman only):

`podman restart {{[-l|--latest]}}`

- Restart only running containers:

`podman restart {{[-f|--filter]}} status=running`

- Restart all containers, including stopped ones:

`podman restart {{[-a|--all]}}`
