# podman diff

> Display the changes made to the file system of a container or image.
> Added files are marked with `A`, changed files with `C`, and deleted files with `D`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-diff.1.html>.

- Display the changes made to a container's file system:

`podman diff {{container_name}}`

- Display the changes made to an image's file system compared to its parent layer:

`podman diff {{image}}`

- Display the changes between two containers or images:

`podman diff {{container_or_image1}} {{container_or_image2}}`

- Display the changes made to the most recently created container:

`podman diff {{[-l|--latest]}}`

- Display the changes as JSON:

`podman diff --format json {{container_name}}`
