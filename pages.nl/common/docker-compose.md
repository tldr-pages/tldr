# docker compose

> Draai en beheer Docker-applicaties met meerdere containers.
> Sommige subcommando's zoals `up`, `down`, `logs`, `stop`, etc. hebben hun eigen documentatie.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/compose/>.

- Toon alle draaiende containers:

`docker compose ps`

- Maak alle containers aan en start ze op de achtergrond met een `docker-compose.yml`-bestand uit de huidige map:

`docker compose up {{[-d|--detach]}}`

- Start alle containers en bouw ze indien nodig opnieuw:

`docker compose up --build`

- Start alle containers met een opgegeven projectnaam en een alternatief compose-bestand:

`docker compose {{[-p|--project-name]}} {{projectnaam}} {{[-f|--file]}} {{pad/naar/bestand}} up`

- Stop alle draaiende containers:

`docker compose stop`

- Stop en verwijder alle containers, netwerken, images en volumes:

`docker compose down --rmi all {{[-v|--volumes]}}`

- Volg de logs van alle containers:

`docker compose logs {{[-f|--follow]}}`

- Volg de logs van een specifieke container:

`docker compose logs {{[-f|--follow]}} {{containernaam}}`
