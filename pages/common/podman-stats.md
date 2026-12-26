# podman stats

> Display a live stream of resource usage statistics of containers.
> See also: `podman ps`, `podman top`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-stats.1.html>.

- Display a live stream of resource usage of all running containers:

`podman stats`

- Display the resource usage of specific containers:

`podman stats {{container_name1 container_name2 ...}}`

- Display the resource usage of all containers, including stopped ones:

`podman stats {{[-a|--all]}}`

- Display the resource usage of the most recently created container:

`podman stats {{[-l|--latest]}}`

- Display a single snapshot instead of a live stream:

`podman stats --no-stream`

- Display the statistics with a specific interval between updates:

`podman stats {{[-i|--interval]}} {{seconds}}`

- Display the statistics using a custom format:

`podman stats --no-stream --format "table \{\{.Name\}\} \{\{.CPUPerc\}\} \{\{.MemUsage\}\}"`
