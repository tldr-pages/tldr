# docker search

> Zoek naar Docker-images op Docker Hub.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/search/>.

- Zoek naar Docker-images op naam of trefwoord:

`docker search {{trefwoord}}`

- Zoek naar images en toon alleen officiële:

`docker search {{[-f|--filter]}} is-official=true {{trefwoord}}`

- Zoek naar images en toon alleen geautomatiseerde builds:

`docker search {{[-f|--filter]}} is-automated=true {{trefwoord}}`

- Zoek naar images met een minimaal aantal sterren:

`docker search {{[-f|--filter]}} stars={{aantal}} {{trefwoord}}`

- Beperk het aantal resultaten:

`docker search --limit {{aantal}} {{trefwoord}}`

- Pas het uitvoerformaat aan:

`docker search {{[-f|--format]}} "\{\{.Name\}\}: \{\{.Description\}\}" {{trefwoord}}`
