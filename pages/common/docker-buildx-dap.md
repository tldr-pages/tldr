# docker buildx dap

> Start a build debugger that uses the Debug Adapter Protocol (DAP) over `stdin` and `stdout`.
> Note: This command is usually started by an editor plugin, such as the Docker extension for Visual Studio Code, whose launch configuration overrides the context path, `--file`, and `--target` if it sets them.
> More information: <https://docs.docker.com/reference/cli/docker/buildx/dap/build>.

- Start a debug adapter for the build context in the current directory:

`docker buildx dap build .`

- Start a debug adapter for a build context in a specific directory:

`docker buildx dap build {{path/to/directory}}`

- Start a debug adapter using a specific builder instance:

`docker buildx --builder {{builder_name}} dap build .`

- Start a debug adapter passing build-time variables:

`docker buildx dap build --build-arg {{NAME=value}} .`

- Start a debug adapter for a specific stage of a specific Dockerfile:

`docker buildx dap build {{[-f|--file]}} {{path/to/Dockerfile}} --target {{stage_name}} .`
