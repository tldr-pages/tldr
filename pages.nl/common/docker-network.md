# docker network

> Maak en beheer Docker-netwerken.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/network/>.

- Toon alle beschikbare en geconfigureerde netwerken op de Docker-daemon:

`docker network ls`

- Maak een door de gebruiker gedefinieerd netwerk aan:

`docker network create {{[-d|--driver]}} {{driver_naam}} {{netwerk_naam}}`

- Toon gedetailleerde informatie over een of meer netwerken:

`docker network inspect {{netwerk_naam1 netwerk_naam2 ...}}`

- Verbind een container met een netwerk via een naam of ID:

`docker network connect {{netwerk_naam}} {{container_naam|id}}`

- Verbreek de verbinding van een container met een netwerk:

`docker network disconnect {{netwerk_naam}} {{container_naam|id}}`

- Verwijder alle ongebruikte netwerken (waarnaar geen enkele container verwijst):

`docker network prune`

- Verwijder een of meer ongebruikte netwerken:

`docker network rm {{netwerk_naam1 netwerk_naam2 ...}}`
