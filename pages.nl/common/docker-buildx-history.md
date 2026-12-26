# docker buildx history

> Werk met buildrecords van een builder.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/history>.

- Toon buildrecords van de huidige builder:

`docker buildx history ls`

- Toon alleen mislukte builds:

`docker buildx history ls --filter status=error`

- Toon details van de meest recente build:

`docker buildx history inspect`

- Toon details van een build in een specifiek formaat:

`docker buildx history inspect {{build_id}} --format {{pretty|json}}`

- Toon de logs van de build vóór de meest recente:

`docker buildx history logs ^1`

- Exporteer een buildrecord naar een bestand:

`docker buildx history export {{build_id}} {{[-o|--output]}} {{pad/naar/bestand.dockerbuild}}`

- Verwijder specifieke buildrecords:

`docker buildx history rm {{build_id1 build_id2 ...}}`

- Verwijder alle buildrecords van de huidige builder:

`docker buildx history rm --all`
