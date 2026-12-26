# podman attach

> Attach to a running container to view its output or control it.
> Detach from the container without stopping it with the default key sequence `Ctrl + P, Ctrl + Q`.
> See also: `podman exec`, `podman logs`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-attach.1.html>.

- Attach to a running container:

`podman attach {{container_name}}`

- Attach to the most recently created container:

`podman attach {{[-l|--latest]}}`

- Attach to a container without attaching `stdin`:

`podman attach --no-stdin {{container_name}}`

- Attach to a container using a custom key sequence for detaching:

`podman attach --detach-keys "{{ctrl-x}}" {{container_name}}`
