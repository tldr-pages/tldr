# docker volume

> Beheer Docker-volumes.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/volume/>.

- Maak een volume aan:

`docker volume create {{volume_naam}}`

- Maak een volume aan met een specifiek label:

`docker volume create --label {{label}} {{volume_naam}}`

- Maak een `tmpfs`-volume aan met een grootte van 100 MiB en een uid van 1000:

`docker volume create {{[-o|--opt]}} {{type}}={{tmpfs}} {{[-o|--opt]}} {{device}}={{tmpfs}} {{[-o|--opt]}} {{o}}={{size=100m,uid=1000}} {{volume_naam}}`

- Toon alle volumes:

`docker volume ls`

- Verwijder een volume:

`docker volume rm {{volume_naam}}`

- Toon informatie over een volume:

`docker volume inspect {{volume_naam}}`

- Verwijder alle ongebruikte lokale volumes:

`docker volume prune`

- Toon de help voor een subcommando:

`docker volume {{subcommando}} --help`
