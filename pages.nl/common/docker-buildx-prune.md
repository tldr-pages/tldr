# docker buildx prune

> Verwijder de build-cache.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/prune/>.

- Verwijder de build-cache van de momenteel actieve builder:

`docker buildx prune`

- Verwijder cache-items op basis van een specifiek filter:

`docker buildx prune --filter "{{type=source.local}}"`

- Verwijder de minst recent gebruikte cache-items totdat de cachegrootte onder een bepaalde limiet ligt:

`docker buildx prune --max-used-space {{128mb}}`

- Verwijder de minst recent gebruikte cache-items totdat een bepaalde hoeveelheid vrije schijfruimte beschikbaar is:

`docker buildx prune --reserved-space {{2gb}}`
