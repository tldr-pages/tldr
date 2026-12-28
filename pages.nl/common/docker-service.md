# docker service

> Beheer de services op een Docker-daemon.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/service/>.

- Toon de services op een Docker-daemon:

`docker service ls`

- Maak een nieuwe service aan:

`docker service create --name {{service_naam}} {{image}}:{{tag}}`

- Toon gedetailleerde informatie over een of meer services:

`docker service inspect {{service_naam_of_id1 service_naam_of_id2 ...}}`

- Toon de taken van een of meer services:

`docker service ps {{service_naam_of_id1 service_naam_of_id2 ...}}`

- Schaal naar een specifiek aantal replica's voor een door spaties gescheiden lijst van services:

`docker service scale {{service_naam}}={{aantal_replicas}}`

- Verwijder een of meer services:

`docker service rm {{service_naam_of_id1 service_naam_of_id2 ...}}`
