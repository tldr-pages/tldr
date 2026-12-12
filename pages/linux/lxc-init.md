# lxc init

> Create LXD instances from images without starting them.
> More information: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/init/>.

- Create a container from an image without starting it:

`lxc init {{ubuntu:24.04}} {{instance_name}}`

- Create a container with configuration from a YAML file:

`lxc init {{ubuntu:24.04}} {{instance_name}} < {{path/to/config.yaml}}`

- Create a virtual machine:

`lxc init {{ubuntu:24.04}} {{instance_name}} --vm`

- Create a container with specific profiles:

`lxc init {{ubuntu:24.04}} {{instance_name}} {{[-p|--profile]}} {{profile1}} {{[-p|--profile]}} {{profile2}}`

- Create a virtual machine with a number of vCPUs and an amount of memory:

`lxc init {{ubuntu:24.04}} {{instance_name}} --vm {{[-c|--config]}} limits.cpu={{4}} {{[-c|--config]}} limits.memory={{4GiB}}`
