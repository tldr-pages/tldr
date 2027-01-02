# lxc-execute

> Start an LXC container and run a command via `lxc-init`.
> See also: `lxc-attach`.
> More information: <https://linuxcontainers.org/lxc/manpages/man1/lxc-execute.1.html>.

- Run a command inside a specific container:

`sudo lxc-execute {{[-n|--name]}} {{container_name}} -- {{command}}`

- Run a container as a daemon in the background:

`sudo lxc-execute {{[-n|--name]}} {{container_name}} {{[-d|--daemon]}} -- {{command}}`

- Specify an alternate container configuration file:

`sudo lxc-execute {{[-n|--name]}} {{container_name}} {{[-f|--rcfile]}} {{path/to/config}} -- {{command}}`

- Override a configuration variable:

`sudo lxc-execute {{[-n|--name]}} {{container_name}} {{[-s|--define]}} {{key}}={{value}} -- {{command}}`

- Run the command with a specific user ID and group ID inside the container:

`sudo lxc-execute {{[-n|--name]}} {{container_name}} {{[-u|--uid]}} {{1000}} {{[-g|--gid]}} {{1000}} -- {{command}}`
