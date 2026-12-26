# docker buildx create

> Maak een nieuwe builder-instantie aan.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/create/>.

- Maak een nieuwe builder-instantie aan met de standaard Docker-context:

`docker buildx create`

- Maak een nieuwe builder-instantie aan met een specifieke naam:

`docker buildx create --name {{buildernaam}}`

- Maak een nieuwe builder-instantie aan en stel deze direct in als de huidige actieve builder:

`docker buildx create --name {{buildernaam}} --use`

- Maak een nieuwe builder-instantie aan met een specifieke driver (standaard `docker`):

`docker buildx create --driver {{docker-container|kubernetes|remote|...}}`

- Maak een nieuwe builder-instantie aan met specifieke ondersteunde platformen:

`docker buildx create --platform {{linux/amd64,linux/arm64,...}}`

- Voeg een nieuwe node toe aan een bestaande builder:

`docker buildx create --name {{buildernaam}} --append {{context|endpoint}}`

- Maak een nieuwe builder-instantie aan met specifieke BuildKit-daemonvlaggen:

`docker buildx create --buildkitd-flags "{{--debug --debugaddr 0.0.0.0:6666}}"`

- Maak een nieuwe builder-instantie aan en start deze direct op:

`docker buildx create --name {{buildernaam}} --bootstrap`
