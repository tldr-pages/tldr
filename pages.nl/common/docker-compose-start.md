# docker compose start

> Start bestaande containers voor services.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/start/>.

- Start bestaande containers voor alle services:

`docker compose start`

- Start bestaande containers voor een of meer services:

`docker compose start {{service1 service2 ...}}`

- Simuleer het starten van bestaande containers:

`docker compose start --dry-run`

- Start bestaande containers en wacht tot de services draaien of gezond zijn:

`docker compose start --wait`

- Start bestaande containers en wacht maximaal een opgegeven aantal seconden:

`docker compose start --wait --wait-timeout {{seconden}}`
