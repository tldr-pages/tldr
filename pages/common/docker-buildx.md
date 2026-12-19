# docker buildx

> Build images with BuildKit and manage builder instances.
> Some subcommands such as `build`, `create`, `ls`, `prune`, etc. have their own usage documentation.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/>.

- Build an image from the Dockerfile in the current directory and tag it:

`docker buildx build {{[-t|--tag]}} {{image:tag}} .`

- Build an image for multiple platforms and push it to a registry:

`docker buildx build --platform {{linux/amd64,linux/arm64}} --push {{[-t|--tag]}} {{registry.example.com/image:tag}} .`

- List builder instances:

`docker buildx ls`

- Create a new builder instance and set it as the current one:

`docker buildx create --name {{builder_name}} --use`

- Run a subcommand with a specific builder instance instead of the current one:

`docker buildx --builder {{builder_name}} build .`

- Display version information:

`docker buildx version`
