# docker buildx history

> Work with build records of a builder.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/history>.

- List build records for the current builder:

`docker buildx history ls`

- List only failed builds:

`docker buildx history ls --filter "status=error"`

- Show details of the most recent build:

`docker buildx history inspect`

- Show details of a specific build in JSON format:

`docker buildx history inspect {{build_id}} --format {{[pretty|json]}}`

- Print the logs of the build before the most recent one:

`docker buildx history logs ^1`

- Export a build record to a file:

`docker buildx history export {{build_id}} {{[-o|--output]}} {{path/to/file.dockerbuild}}`

- Remove specific build records:

`docker buildx history rm {{build_id1 build_id2 ...}}`

- Remove all build records of the current builder:

`docker buildx history rm --all`
