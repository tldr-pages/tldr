# apptainer verify

> Verifieer digitale handtekeningen van SIF-containerimages.
> Zie ook: `apptainer-sign`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_verify.html>.

- Verifieer een containerimage met de standaard PGP-sleutelbos:

`apptainer verify {{pad/naar/image.sif}}`

- Verifieer een containerimage met een specifiek publieke-sleutelbestand:

`apptainer verify --key {{pad/naar/publiek.pem}} {{pad/naar/image.sif}}`

- Verifieer een containerimage met een certificaatbestand:

`apptainer verify --certificate {{pad/naar/certificaat.pem}} {{pad/naar/image.sif}}`

- Verifieer alle objecten in de image:

`apptainer verify {{[-a|--all]}} {{pad/naar/image.sif}}`

- Verifieer een specifieke objectgroep binnen de image:

`apptainer verify {{[-g|--group-id]}} {{groep_id}} {{pad/naar/image.sif}}`

- Verifieer een specifiek object via ID binnen de image:

`apptainer verify {{[-i|--sif-id]}} {{object_id}} {{pad/naar/image.sif}}`

- Toon verificatieresultaten in JSON-formaat:

`apptainer verify {{[-j|--json]}} {{pad/naar/image.sif}}`

- Toon de help:

`apptainer verify {{[-h|--help]}}`
