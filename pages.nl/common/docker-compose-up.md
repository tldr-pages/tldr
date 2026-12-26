# docker compose up

> Start en draai Docker-services die in een Compose-bestand zijn gedefinieerd.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/up/>.

- Start alle services die in het docker-compose-bestand zijn gedefinieerd:

`docker compose up`

- Start services op de achtergrond (detached-modus):

`docker compose up {{[-d|--detach]}}`

- Start services en bouw de images opnieuw voordat ze worden gestart:

`docker compose up --build`

- Start alleen specifieke services:

`docker compose up {{service1 service2 ...}}`

- Start services met een aangepast compose-bestand:

`docker compose {{[-f|--file]}} {{pad/naar/config}} up`

- Start services en verwijder verweesde containers:

`docker compose up --remove-orphans`

- Start services met geschaalde instanties:

`docker compose up --scale {{service}}={{aantal}}`

- Start services en toon logs met tijdstempels:

`docker compose up --timestamps`
