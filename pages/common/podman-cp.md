# podman cp

> Copy files or directories between containers or between a container and the host.
> More information: <https://docs.podman.io/en/latest/markdown/podman-cp.1.html>.

- Copy a file or directory from the host to a container:

`podman cp {{path/to/file_or_directory_on_host}} {{container_name}}:{{path/to/file_or_directory_in_container}}`

- Copy a file or directory from a container to the host:

`podman cp {{container_name}}:{{path/to/file_or_directory_in_container}} {{path/to/file_or_directory_on_host}}`

- Copy a file or directory from one container to another:

`podman cp {{container_name1}}:{{path/to/file_or_directory}} {{container_name2}}:{{path/to/file_or_directory}}`

- Replace a file in a container with a directory of the same name:

`podman cp --overwrite {{path/to/directory}} {{container_name}}:{{path/to/parent_directory}}/`

- Stream a directory as a `tar` archive into an existing directory in a container:

`tar {{[-c|--create]}} {{[-f|--file]}} - {{path/to/directory}} | podman cp - {{container_name}}:{{path/to/directory_in_container}}`
