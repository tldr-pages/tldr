# docker compose logs

> Bekijk de uitvoer van containers in een Docker Compose-applicatie.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/logs/>.

- Toon de logs van alle services:

`docker compose logs`

- Toon de logs van een specifieke service:

`docker compose logs {{servicenaam}}`

- Toon de logs en volg nieuwe uitvoer (zoals `tail --follow`):

`docker compose logs {{[-f|--follow]}}`

- Toon de logs met tijdstempels:

`docker compose logs {{[-t|--timestamps]}}`

- Toon alleen de laatste `n` regels van de logs van elke container:

`docker compose logs {{[-n|--tail]}} {{n}}`

- Toon de logs vanaf een bepaald tijdstip:

`docker compose logs --since {{tijdstempel}}`

- Toon de logs tot een bepaald tijdstip:

`docker compose logs --until {{tijdstempel}}`

- Toon de logs van meerdere specifieke services:

`docker compose logs {{service1 service2 ...}}`
