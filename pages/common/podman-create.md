# podman create

> Create a new container without starting it.
> See also: `podman start`, `podman run`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-create.1.html>.

- Create a container from an image:

`podman create {{image:tag}}`

- Create a container with a specific name:

`podman create --name {{container_name}} {{image:tag}}`

- Create a container that runs a specific command:

`podman create {{image:tag}} {{command}}`

- Create an interactive container with a pseudo-TTY:

`podman create {{[-i|--interactive]}} {{[-t|--tty]}} {{image:tag}} {{command}}`

- Create a container with a published port:

`podman create {{[-p|--publish]}} {{host_port}}:{{container_port}} {{image:tag}}`

- Create a container with an environment variable:

`podman create {{[-e|--env]}} {{name}}={{value}} {{image:tag}}`

- Create a container with a mounted volume:

`podman create {{[-v|--volume]}} {{path/to/host_directory}}:{{path/to/container_directory}} {{image:tag}}`

- Create a container that is removed automatically when it exits:

`podman create --rm {{image:tag}}`
