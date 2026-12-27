# podman push

> Push an image to a registry or another location.
> Remote clients can only push images to registries.
> See also: `podman login`, `podman tag`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-push.1.html>.

- Push an image to a registry, using its own name:

`podman push {{registry_host}}/{{name}}:{{tag}}`

- Push a local image to a registry under a different name:

`podman push {{image}} {{registry_host}}/{{name}}:{{tag}}`

- Push an image to a registry using an authentication file:

`podman push --authfile {{path/to/auth.json}} {{image}} {{registry_host}}/{{name}}:{{tag}}`

- Push an image to a registry without showing progress output:

`podman push {{[-q|--quiet]}} {{image}} {{registry_host}}/{{name}}:{{tag}}`

- Push an image without TLS verification:

`podman push --tls-verify=false {{image}} {{registry_host}}/{{name}}:{{tag}}`

- Push an image to a registry using a specific manifest format:

`podman push {{[-f|--format]}} {{oci|v2s2}} {{image}} {{registry_host}}/{{name}}:{{tag}}`

- Save an image to a local directory:

`podman push {{image}} dir:{{path/to/directory}}`

- Save an image to a Docker archive file:

`podman push {{image}} docker-archive:{{path/to/file.tar}}`
