# podman rm

> Verwijder een of meer containers.
> Meer informatie: <https://docs.podman.io/en/latest/markdown/podman-rm.1.html>.

- Verwijder een of meer gestopte containers:

`podman rm {{containernaam1 containernaam2 ...}}`

- Forceer het verwijderen van een draaiende of gepauzeerde container:

`podman rm {{[-f|--force]}} {{containernaam}}`

- Verwijder een container en de bijbehorende anonieme volumes:

`podman rm {{[-v|--volumes]}} {{containernaam}}`

- Verwijder een container en alle containers die ervan afhankelijk zijn:

`podman rm --depend {{containernaam}}`

- Verwijder alle beëindigde containers:

`podman rm --filter status=exited`

- Forceer het verwijderen van alle containers, ongeacht hun status:

`podman rm {{[-f|--force]}} {{[-a|--all]}}`

- Verwijder containers zonder een foutmelding als ze niet bestaan:

`podman rm {{[-i|--ignore]}} {{containernaam1 containernaam2 ...}}`
