# docker compose down

> Stop en verwijder containers, netwerken, images en volumes die zijn aangemaakt door `docker compose up`.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/down/>.

- Stop en verwijder alle containers en netwerken:

`docker compose down`

- Stop en verwijder containers, netwerken en alle images die door services worden gebruikt:

`docker compose down --rmi all`

- Stop en verwijder containers, netwerken en alleen images zonder aangepaste tag:

`docker compose down --rmi local`

- Stop en verwijder containers, netwerken en alle volumes:

`docker compose down {{[-v|--volumes]}}`

- Stop en verwijder alles, inclusief verweesde containers:

`docker compose down --remove-orphans`

- Stop en verwijder containers met een alternatief compose-bestand:

`docker compose {{[-f|--file]}} {{pad/naar/config}} down`

- Stop en verwijder containers met een aangepaste timeout in seconden:

`docker compose down {{[-t|--timeout]}} {{timeout}}`

- Verwijder containers van services die niet in het Compose-bestand zijn gedefinieerd:

`docker compose down --remove-orphans {{[-v|--volumes]}}`
