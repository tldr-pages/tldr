# podman pause

> Suspend all processes in one or more containers.
> More information: <https://docs.podman.io/en/latest/markdown/podman-pause.1.html>.

- Pause one or more running containers:

`podman pause {{container_name1 container_name2 ...}}`

- Pause all running containers:

`podman pause {{[-a|--all]}}`

- Pause containers that match a specific filter:

`podman pause {{[-f|--filter]}} {{key=value}}`
