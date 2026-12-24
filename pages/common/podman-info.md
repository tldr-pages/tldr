# podman info

> Display system information about Podman, including the host, storage, and registries.
> More information: <https://docs.podman.io/en/latest/markdown/podman-info.1.html>.

- Display system information:

`podman info`

- Display system information as JSON:

`podman info {{[-f|--format]}} json`

- Display the host architecture:

`podman info {{[-f|--format]}} "\{\{.Host.Arch\}\}"`

- Display the storage driver:

`podman info {{[-f|--format]}} "\{\{.Store.GraphDriverName\}\}"`
