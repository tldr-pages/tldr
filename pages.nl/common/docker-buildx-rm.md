# docker buildx rm

> Verwijder een of meer builder-instanties.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/buildx/rm/>.

- Verwijder een builder-instantie:

`docker buildx rm {{buildernaam}}`

- Verwijder alle inactieve builders:

`docker buildx rm --all-inactive`

- Verwijder alle inactieve builders zonder om bevestiging te vragen:

`docker buildx rm --all-inactive {{[-f|--force]}}`
