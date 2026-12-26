# docker compose stop

> Stop draaiende containers zonder ze te verwijderen.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/stop>.

- Stop alle draaiende services:

`docker compose stop`

- Stop specifieke services:

`docker compose stop {{service_1 service_2 ...}}`

- Stop met een aangepaste afsluit-timeout in seconden:

`docker compose stop {{[-t|--timeout]}} {{seconden}}`

- Stop services die zijn gedefinieerd in een specifiek compose-bestand:

`docker compose {{[-f|--file]}} {{pad/naar/compose_bestand}} stop`

- Simuleer de handelingen zonder ze uit te voeren:

`docker compose stop --dry-run`

- Stop specifieke services met een aangepaste timeout:

`docker compose stop {{[-t|--timeout]}} {{seconden}} {{service_1 service_2 ...}}`
