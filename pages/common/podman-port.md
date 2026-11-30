# podman port

> List port mappings for containers.
> More information: <https://docs.podman.io/en/latest/markdown/podman-port.1.html>.

- List all port mappings for a container:

`podman port {{container}}`

- Show the host address and port mapped to a specific container port:

`podman port {{container}} {{80/tcp}}`

- List port mappings for all running containers:

`podman port {{[-a|--all]}}`
