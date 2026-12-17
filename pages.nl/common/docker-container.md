# docker container

> Beheer Docker-containers.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/container/>.

- Toon momenteel draaiende Docker-containers:

`docker {{[ps|container ls]}}`

- Start een of meer gestopte containers:

`docker {{[start|container start]}} {{container1_naam container2_naam ...}}`

- Beëindig een of meer draaiende containers geforceerd:

`docker {{[kill|container kill]}} {{container1_naam container2_naam ...}}`

- Stop een of meer draaiende containers:

`docker {{[stop|container stop]}} {{container1_naam container2_naam ...}}`

- Pauzeer alle processen binnen een of meer containers:

`docker {{[pause|container pause]}} {{container1_naam container2_naam ...}}`

- Toon gedetailleerde informatie over een of meer containers:

`docker container inspect {{container1_naam container2_naam ...}}`

- Exporteer het bestandssysteem van een container als `.tar`-archief:

`docker {{[export|container export]}} {{container_naam}}`

- Maak een nieuwe image van de wijzigingen van een container:

`docker {{[commit|container commit]}} {{container_naam}}`
