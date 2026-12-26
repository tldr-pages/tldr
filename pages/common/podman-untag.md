# podman untag

> Remove one or more names from a local image.
> See also: `podman tag`, `podman rmi`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-untag.1.html>.

- Remove all names from an image:

`podman untag {{image}}`

- Remove a specific name from an image:

`podman untag {{image}} {{name}}:{{tag}}`

- Remove multiple names from an image:

`podman untag {{image}} {{name1}}:{{tag1}} {{name2}}:{{tag2}}`
