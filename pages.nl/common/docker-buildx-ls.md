# docker buildx ls

> Toon builder-instanties en bijbehorende nodes.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/ls/>.

- Toon builder-instanties:

`docker buildx ls`

- Formatteer de uitvoer met een Go-template:

`docker buildx ls --format "\{\{.NAME\}\}: \{\{.DriverEndpoint\}\}"`
