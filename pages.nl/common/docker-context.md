# docker context

> Schakel tussen contexten om meerdere Docker-omgevingen te beheren.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/context/>.

- Maak een context aan met een specifiek Docker-endpoint:

`docker context create {{context_naam}} --docker "host={{tcp://remote-host:2375}}"`

- Maak een context aan op basis van de omgevingsvariabele `$DOCKER_HOST`:

`docker context create {{context_naam}}`

- Schakel naar een context:

`docker context use {{context_naam}}`

- Toon alle contexten:

`docker context ls`
