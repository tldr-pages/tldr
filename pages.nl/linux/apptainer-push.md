# apptainer push

> Push containerimages naar externe registries.
> Zie ook: `apptainer-pull`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_push.html>.

- Push een container naar de Container Library:

`apptainer push {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Push een container naar een OCI-registry:

`apptainer push {{pad/naar/image.sif}} oras://{{registry/namespace/image}}:{{tag}}`

- Push een niet-ondertekende container (sla handtekeningverificatie over):

`apptainer push {{[-U|--allow-unsigned]}} {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Push een container met een beschrijving (alleen bibliotheek):

`apptainer push {{[-D|--description]}} "{{beschrijving}}" {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Toon de help:

`apptainer push {{[-h|--help]}}`
