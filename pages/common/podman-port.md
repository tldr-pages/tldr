# podman port

> List port mappings of containers.
> See also: `podman ps`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-port.1.html>.

- List all port mappings of a container:

`podman port {{container_name}}`

- Show the host address and port mapped to a specific container port:

`podman port {{container_name}} {{container_port}}/{{tcp|udp}}`

- List port mappings of all running containers:

`podman port {{[-a|--all]}}`

- List port mappings of the most recently created container:

`podman port {{[-l|--latest]}}`
