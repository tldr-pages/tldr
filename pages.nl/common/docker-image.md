# docker image

> Beheer Docker-images.
> Zie ook: `docker build`.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/image/>.

- Toon lokale Docker-images:

`docker {{[images|image ls]}}`

- Verwijder ongebruikte lokale Docker-images:

`docker image prune`

- Verwijder alle ongebruikte images (niet alleen die zonder tag):

`docker image prune {{[-a|--all]}}`

- Toon de geschiedenis van een lokale Docker-image:

`docker {{[history|image history]}} {{image}}`
