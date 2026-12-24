# podman volume

> Beheer Podman-volumes.
> Meer informatie: <https://docs.podman.io/en/latest/markdown/podman-volume.1.html>.

- Toon lokale volumes:

`podman volume ls`

- Maak een benoemd volume aan:

`podman volume create {{volumenaam}}`

- Exporteer de inhoud van een volume naar een `.tar`-bestand:

`podman volume export {{[-o|--output]}} {{pad/naar/bestand.tar}} {{volumenaam}}`

- Importeer de inhoud van een tarball in een bestaand podman-volume:

`podman volume import {{volumenaam}} {{pad/naar/bestand.tar}}`

- Verwijder alle ongebruikte volumes:

`podman volume prune {{[-a|--all]}}`
