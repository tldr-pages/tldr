# podman logs

> Toon de logs van een of meer containers.
> Meer informatie: <https://docs.podman.io/en/latest/markdown/podman-logs.1.html>.

- Toon de logs van een container:

`podman logs {{containernaam}}`

- Toon de logs van een container en volg nieuwe uitvoer:

`podman logs {{[-f|--follow]}} {{containernaam}}`

- Toon de laatste 10 regels van de logs:

`podman logs --tail 10 {{containernaam}}`

- Toon de logs met tijdstempels:

`podman logs {{[-t|--timestamps]}} {{containernaam}}`

- Toon de logs van de afgelopen 10 minuten:

`podman logs --since 10m {{containernaam}}`

- Toon de logs van meerdere containers, voorafgegaan door de containernaam:

`podman logs {{[-n|--names]}} {{containernaam1 containernaam2 ...}}`

- Toon de logs van de laatst aangemaakte container:

`podman logs {{[-l|--latest]}}`
