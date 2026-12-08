# podman network

> Maak en beheer Podman-netwerken.
> Meer informatie: <https://docs.podman.io/en/latest/markdown/podman-network.1.html>.

- Toon alle beschikbare netwerken:

`podman network ls`

- Maak een door de gebruiker gedefinieerd netwerk aan:

`podman network create {{netwerknaam}}`

- Toon gedetailleerde informatie over een of meer netwerken:

`podman network inspect {{netwerknaam1 netwerknaam2 ...}}`

- Koppel een container aan een netwerk:

`podman network connect {{netwerknaam}} {{containernaam}}`

- Ontkoppel een container van een netwerk:

`podman network disconnect {{netwerknaam}} {{containernaam}}`

- Verwijder alle ongebruikte netwerken:

`podman network prune`

- Verwijder een of meer netwerken:

`podman network rm {{netwerknaam1 netwerknaam2 ...}}`

- Controleer of een netwerk bestaat:

`podman network exists {{netwerknaam}}`
