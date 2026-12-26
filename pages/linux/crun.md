# crun

> Fast and lightweight runtime for running OCI containers.
> More information: <https://manned.org/crun>.

- Generate a default OCI configuration file (`config.json`):

`crun spec`

- Generate an OCI configuration file for rootless containers:

`crun spec --rootless`

- Create and run a container from a bundle directory:

`sudo crun run {{[-b|--bundle]}} {{path/to/bundle}} {{container_id}}`

- Start a previously created container:

`sudo crun start {{container_id}}`

- List known containers:

`sudo crun list`

- Execute a command inside a running container:

`sudo crun exec {{container_id}} {{command}}`

- Send a signal by name or number to a container's init process (defaults to SIGTERM):

`sudo crun kill {{container_id}} {{signal}}`

- Delete a container, killing it first if it is running:

`sudo crun delete {{[-f|--force]}} {{container_id}}`
