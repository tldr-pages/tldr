# apptainer pull

> Haal containerimages op van externe bronnen.
> Zie ook: `apptainer-push`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_pull.html>.

- Haal een container op van Docker Hub:

`apptainer pull {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Haal een container op uit de Container Library:

`apptainer pull {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Haal een container op uit een OCI-registry:

`apptainer pull {{pad/naar/image.sif}} oras://{{registry/namespace/image}}:{{tag}}`

- Haal een container op voor een specifieke architectuur:

`apptainer pull --arch {{amd64|arm64|ppc64le}} {{pad/naar/image.sif}} library://{{image}}:{{tag}}`

- Forceer het overschrijven van een bestaand imagebestand:

`apptainer pull {{[-F|--force]}} {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Haal een container op als beschrijfbare sandbox-map:

`apptainer pull --sandbox {{pad/naar/map}} docker://{{image}}:{{tag}}`

- Haal een container op zonder de cache te gebruiken:

`apptainer pull --disable-cache {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Toon de help:

`apptainer pull {{[-h|--help]}}`
