# proot-distro

> Install and use Linux distributions on Android or Linux without root access.
> More information: <https://github.com/termux/proot-distro>.

- Install a distribution as a container from a Docker image:

`proot-distro install {{ubuntu:24.04}}`

- Start a shell in a container:

`proot-distro login {{container_name}}`

- Run a command in a container:

`proot-distro login {{container_name}} -- {{command}}`

- List all installed containers:

`proot-distro list`

- Permanently delete a container and all its data, without confirmation:

`proot-distro remove {{container_name}}`
