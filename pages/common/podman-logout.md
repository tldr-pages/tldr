# podman logout

> Remove the cached credentials for a container registry.
> See also: `podman login`.
> More information: <https://docs.podman.io/en/latest/markdown/podman-logout.1.html>.

- Log out of a registry:

`podman logout {{registry_host}}`

- Log out of all registries:

`podman logout {{[-a|--all]}}`

- Log out of a registry using a specific authentication file:

`podman logout --authfile {{path/to/auth.json}} {{registry_host}}`
