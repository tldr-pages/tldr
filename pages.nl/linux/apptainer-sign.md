# apptainer sign

> Voeg digitale handtekeningen toe aan een SIF-containerimage.
> Zie ook: `apptainer-verify`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_sign.html>.

- Onderteken een containerimage met de standaard PGP-sleutel:

`apptainer sign {{pad/naar/image.sif}}`

- Onderteken een containerimage met een specifiek privésleutelbestand:

`apptainer sign --key {{pad/naar/privé.pem}} {{pad/naar/image.sif}}`

- Onderteken een containerimage met een specifieke PGP-sleutelindex:

`apptainer sign {{[-k|--keyidx]}} {{sleutelindex}} {{pad/naar/image.sif}}`

- Onderteken een specifieke objectgroep binnen de image:

`apptainer sign {{[-g|--group-id]}} {{groep_id}} {{pad/naar/image.sif}}`

- Onderteken een specifiek object via ID binnen de image:

`apptainer sign {{[-i|--sif-id]}} {{object_id}} {{pad/naar/image.sif}}`

- Toon de help:

`apptainer sign {{[-h|--help]}}`
