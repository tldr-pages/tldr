# podman kill

> Send a signal to one or more running containers.
> The default signal is `SIGKILL`.
> See also: `podman stop`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-kill.1.html>.

- Kill one or more containers:

`podman kill {{container_name1 container_name2 ...}}`

- Send a specific signal to a container:

`podman kill {{[-s|--signal]}} {{signal}} {{container_name}}`

- Kill the most recently created container:

`podman kill {{[-l|--latest]}}`

- Kill all running containers:

`podman kill {{[-a|--all]}}`
