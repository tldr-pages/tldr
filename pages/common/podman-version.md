# podman version

> Display the Podman version information.
> More information: <https://docs.podman.io/en/latest/markdown/podman-version.1.html>.

- Display the client and server version information:

`podman version`

- Display the version information as JSON:

`podman version {{[-f|--format]}} json`

- Display only the client version:

`podman version {{[-f|--format]}} "\{\{.Client.Version\}\}"`

- Display only the server API version:

`podman version {{[-f|--format]}} "\{\{.Server.APIVersion\}\}"`
