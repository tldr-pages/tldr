# docker buildx use

> Stel de huidige builder-instantie in.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/use>.

- Stel een specifieke builder-instantie in als de huidige:

`docker buildx use {{buildernaam}}`

- Stel een builder in als standaard voor de huidige context:

`docker buildx use --default {{buildernaam}}`

- Stel een builder in en behoud de wijzigingen over contexten heen:

`docker buildx use --global {{buildernaam}}`
