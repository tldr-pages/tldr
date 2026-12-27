# podman inspect

> Display low-level information about Podman objects.
> More information: <https://docs.podman.io/en/latest/markdown/podman-inspect.1.html>.

- Display information about an object using its name or ID:

`podman inspect {{name_or_id}}`

- Display information about an object of a specific type:

`podman inspect {{[-t|--type]}} {{container|image|volume|network|pod}} {{name_or_id}}`

- Display information about the most recently created container (local Podman only):

`podman inspect {{[-l|--latest]}}`

- Display the status of a container:

`podman inspect {{[-f|--format]}} "\{\{.State.Status\}\}" {{container_name}}`

- Display the configuration of a container as JSON:

`podman inspect {{[-f|--format]}} "\{\{json .Config\}\}" {{container_name}}`

- Display the log file path of a container using the `k8s-file` log driver:

`podman inspect {{[-f|--format]}} "\{\{.HostConfig.LogConfig.Path\}\}" {{container_name}}`

- Display information about a container, including its total file size:

`podman inspect {{[-s|--size]}} {{container_name}}`
