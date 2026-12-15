# docker buildx bake

> Build images from a Bake file using BuildKit.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/bake>.

- Build the default targets defined in the Bake file in the current directory:

`docker buildx bake`

- Build specific targets:

`docker buildx bake {{target1 target2 ...}}`

- Build using a specific Bake file:

`docker buildx bake {{[-f|--file]}} {{path/to/docker-bake.hcl}}`

- Build and load the resulting images into the local Docker image store:

`docker buildx bake --load`

- Build and push the resulting images to a registry:

`docker buildx bake --push`

- Print the resolved build configuration without building:

`docker buildx bake --print`

- List the available targets or variables:

`docker buildx bake --list {{targets|variables}}`

- Set the value of a variable:

`docker buildx bake --var {{name}}={{value}}`
