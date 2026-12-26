# docker container restart

> Herstart één of meer containers.
> Zie ook: `docker container stop`, `docker container start`.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/container/restart/>.

- Herstart een container:

`docker {{[restart|container restart]}} {{container}}`

- Herstart meerdere containers:

`docker {{[restart|container restart]}} {{container1 container2 ...}}`

- Herstart een container en wacht een specifiek aantal seconden voordat deze geforceerd wordt beëindigd:

`docker {{[restart|container restart]}} {{[-t|--timeout]}} {{seconden}} {{container}}`

- Herstart een container en stuur een specifiek signaal om deze te stoppen:

`docker {{[restart|container restart]}} {{[-s|--signal]}} {{signal}} {{container}}`

- Toon de help:

`docker {{[restart|container restart]}} --help`
