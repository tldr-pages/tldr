# apptainer inspect

> Toon metadata van Apptainer-containerimages.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_inspect.html>.

- Toon de labels van een image (standaard):

`apptainer inspect {{pad/naar/image.sif}}`

- Toon het definitiebestand waarmee de image is gebouwd:

`apptainer inspect {{[-d|--deffile]}} {{pad/naar/image.sif}}`

- Toon het runscript van de image:

`apptainer inspect {{[-r|--runscript]}} {{pad/naar/image.sif}}`

- Toon de omgevingsvariabelen van de image:

`apptainer inspect {{[-e|--environment]}} {{pad/naar/image.sif}}`

- Toon alle apps in de container:

`apptainer inspect --list-apps {{pad/naar/image.sif}}`

- Toon alle beschikbare gegevens in JSON-formaat:

`apptainer inspect --all {{pad/naar/image.sif}}`

- Toon de help:

`apptainer inspect {{[-h|--help]}}`
