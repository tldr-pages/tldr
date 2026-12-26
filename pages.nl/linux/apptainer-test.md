# apptainer test

> Voer het testscript uit dat in een Apptainer-containerimage is gedefinieerd.
> Het testscript wordt gedefinieerd in de sectie `%test` van het definitiebestand van de container.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_test.html>.

- Voer het testscript van een container uit:

`apptainer test {{pad/naar/image.sif}}`

- Voer het testscript uit met een bind mount van host naar container:

`apptainer test {{[-B|--bind]}} {{pad/naar/bron}}:{{pad/naar/bestemming}} {{pad/naar/image.sif}}`

- Voer het testscript uit in volledig geïsoleerde modus (afgeschermd bestandssysteem, PID, IPC en schone omgeving):

`apptainer test {{[-C|--containall]}} {{pad/naar/image.sif}}`

- Voer het testscript uit met een beschrijfbare tijdelijke bestandssysteem-overlay:

`apptainer test --writable-tmpfs {{pad/naar/image.sif}}`

- Voer het testscript uit voor een specifieke app binnen een container:

`apptainer test --app {{app_naam}} {{pad/naar/image.sif}}`

- Toon de help:

`apptainer test {{[-h|--help]}}`
