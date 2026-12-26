# apptainer run-help

> Toon door de gebruiker gedefinieerde help voor een Apptainer-containerimage.
> De helptekst wordt gedefinieerd in de sectie `%help` van het definitiebestand van de container.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_run-help.html>.

- Toon de help van een container:

`apptainer run-help {{pad/naar/image.sif}}`

- Toon de help van een specifieke app binnen een container:

`apptainer run-help --app {{app_naam}} {{pad/naar/image.sif}}`

- Toon de help:

`apptainer run-help {{[-h|--help]}}`
