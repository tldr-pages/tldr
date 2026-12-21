# apptainer

> Run and manage Apptainer containers, portable application and compute environments.
> More information: <https://apptainer.org/docs/user/latest/cli.html>.

- Run a container from an image:

`apptainer run {{path/to/image.sif}}`

- Start an interactive shell inside a container:

`apptainer shell {{path/to/image.sif}}`

- Execute a command inside a container without starting a shell:

`apptainer exec {{path/to/image.sif}} {{command}}`

- Pull a container image from Docker Hub or another OCI registry:

`apptainer pull {{path/to/image.sif}} docker://{{ubuntu:latest}}`

- Build an image from an Apptainer definition file:

`apptainer build {{path/to/image.sif}} {{path/to/definition.def}}`

- Show the labels, environment variables, and run script of an image:

`apptainer inspect {{path/to/image.sif}}`
