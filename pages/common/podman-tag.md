# podman tag

> Add one or more additional names to a local image.
> More information: <https://docs.podman.io/en/latest/markdown/podman-tag.1.html>.

- Add a name and tag to an image:

`podman tag {{image}} {{name}}:{{tag}}`

- Add multiple names and tags to an image:

`podman tag {{image}} {{name1}}:{{tag1}} {{name2}}:{{tag2}}`

- Tag an image for a specific registry:

`podman tag {{image}} {{registry_host}}/{{name}}:{{tag}}`
