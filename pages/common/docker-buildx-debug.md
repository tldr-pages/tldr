# docker buildx debug

> Debug a build by opening an interactive shell inside the build environment.
> Note: This command is experimental and requires the `$BUILDX_EXPERIMENTAL` environment variable to be set to `1`.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/debug>.

- Build an image from the current directory and, if a step fails, open an interactive shell in the state of that step:

`docker buildx debug --invoke /bin/sh build .`

- Build an image and always open a shell in the result, even if the build succeeds:

`docker buildx debug --on always --invoke /bin/sh build .`

- Open a shell in a specific stage of a Dockerfile:

`docker buildx debug --on always --invoke /bin/sh build {{[-f|--file]}} {{path/to/Dockerfile}} --target {{stage_name}} .`

- Open a shell with an extra environment variable and a specific working directory:

`docker buildx debug --on always --invoke "args=/bin/sh,env={{NAME=value}},cwd=/{{path/to/directory}}" build .`

- [Interactive] Switch between the debug shell and the monitor console:

`<Ctrl a><c>`

- [Interactive] Reload the build context and rebuild:

`reload`

- [Interactive] Exit the monitor:

`exit`
