# runc

> CLI tool for spawning and running containers according to the OCI specification.
> More information: <https://manned.org/runc>.

- Generate a default OCI configuration file (`config.json`):

`runc spec`

- Generate an OCI configuration file for rootless containers:

`runc spec --rootless`

- Create and run a container from a bundle directory:

`sudo runc run {{[-b|--bundle]}} {{path/to/bundle}} {{container_id}}`

- Start a container previously created with `runc create`:

`sudo runc start {{container_id}}`

- List containers:

`sudo runc list`

- Execute a command inside a running container:

`sudo runc exec {{container_id}} {{command}}`

- Send a signal (name or number, default: SIGTERM) to a container's init process:

`sudo runc kill {{container_id}} {{signal}}`

- Delete a container (forcibly if it is still running):

`sudo runc delete {{[-f|--force]}} {{container_id}}`
