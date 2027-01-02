# podman update

> Update the configuration of an existing container, such as its resource limits and healthchecks.
> See also: `podman create`, `podman inspect`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-update.1.html>.

- Limit the number of CPUs a container can use:

`podman update --cpus {{count}} {{container_name}}`

- Limit the memory of a container (in mebibytes):

`podman update {{[-m|--memory]}} {{limit}}m {{container_name}}`

- Limit the number of processes in a container (use `-1` for unlimited):

`podman update --pids-limit {{count}} {{container_name}}`

- Change the restart policy of a container:

`podman update --restart {{always|no|on-failure|unless-stopped}} {{container_name}}`

- Set a healthcheck command for a container:

`podman update --health-cmd "{{command}}" {{container_name}}`

- Disable the healthcheck of a container:

`podman update --no-healthcheck {{container_name}}`
