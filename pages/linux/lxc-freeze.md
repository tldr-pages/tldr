# lxc-freeze

> Freeze all running processes inside an LXC container.
> See also: `lxc-unfreeze`.
> More information: <https://linuxcontainers.org/lxc/manpages/man1/lxc-freeze.1.html>.

- Freeze all processes in a container:

`sudo lxc-freeze {{[-n|--name]}} {{container_name}}`

- Freeze a container stored in an alternate container path:

`sudo lxc-freeze {{[-n|--name]}} {{container_name}} {{[-P|--lxcpath]}} {{path/to/containers}}`

- Display help:

`lxc-freeze {{[-?|--help]}}`
