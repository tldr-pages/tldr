# apptainer run

> Voer het standaard runscript van een Apptainer-container uit.
> Het runscript wordt gedefinieerd in de sectie `%runscript` van het definitiebestand van de container.
> Zie ook: `apptainer exec`, `apptainer shell`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_run.html>.

- Voer het standaard runscript van een container uit:

`apptainer run {{pad/naar/image.sif}}`

- Voer uit met argumenten die aan het runscript worden doorgegeven:

`apptainer run {{pad/naar/image.sif}} {{arg1 arg2 ...}}`

- Voer uit met een bind mount van host naar container:

`apptainer run {{[-B|--bind]}} {{pad/naar/bron}}:{{pad/naar/bestemming}} {{pad/naar/image.sif}}`

- Voer uit met omgevingsvariabelen:

`apptainer run --env {{variabele}}={{waarde}} {{pad/naar/image.sif}}`

- Voer uit in volledig geïsoleerde modus (afgeschermd bestandssysteem, PID, IPC en schone omgeving):

`apptainer run {{[-C|--containall]}} {{pad/naar/image.sif}}`

- Voer uit met een beschrijfbare tijdelijke bestandssysteem-overlay:

`apptainer run --writable-tmpfs {{pad/naar/image.sif}}`

- Voer uit met NVIDIA GPU-ondersteuning:

`apptainer run --nv {{pad/naar/image.sif}}`

- Toon de help:

`apptainer run {{[-h|--help]}}`
