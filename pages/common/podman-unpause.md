# podman unpause

> Resume all processes in one or more paused containers.
> More information: <https://docs.podman.io/en/latest/markdown/podman-unpause.1.html>.

- Unpause one or more paused containers:

`podman unpause {{container_name1 container_name2 ...}}`

- Unpause all paused containers:

`podman unpause {{[-a|--all]}}`

- Unpause containers that match a specific filter:

`podman unpause {{[-f|--filter]}} {{key=value}}`
