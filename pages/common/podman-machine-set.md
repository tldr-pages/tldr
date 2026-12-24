# podman machine set

> Change settings of a stopped Podman virtual machine.
> More information: <https://docs.podman.io/en/latest/markdown/podman-machine-set.1.html>.

- Set the number of CPUs:

`podman machine set --cpus {{4}} {{name}}`

- Set the disk size in GiB (can only be increased):

`podman machine set --disk-size {{100}} {{name}}`

- Set the memory in MiB:

`podman machine set {{[-m|--memory]}} {{4096}} {{name}}`

- Display help:

`podman machine set --help`
