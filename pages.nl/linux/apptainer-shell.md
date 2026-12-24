# apptainer shell

> Start een interactieve shell binnen een Apptainer-container.
> Zie ook: `apptainer exec`, `apptainer run`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_shell.html>.

- Start een interactieve shell in een container:

`apptainer shell {{pad/naar/image.sif}}`

- Start een shell met een bind mount van host naar container:

`apptainer shell {{[-B|--bind]}} {{pad/naar/bron}}:{{pad/naar/bestemming}} {{pad/naar/image.sif}}`

- Start een shell met omgevingsvariabelen:

`apptainer shell --env {{variabele}}={{waarde}} {{pad/naar/image.sif}}`

- Start een shell in volledig geïsoleerde modus (afgeschermd bestandssysteem, PID, IPC en schone omgeving):

`apptainer shell {{[-C|--containall]}} {{pad/naar/image.sif}}`

- Start een shell met een beschrijfbare tijdelijke bestandssysteem-overlay:

`apptainer shell --writable-tmpfs {{pad/naar/image.sif}}`

- Start een shell met NVIDIA GPU-ondersteuning:

`apptainer shell --nv {{pad/naar/image.sif}}`

- Start een shell met een specifiek shellprogramma:

`apptainer shell {{[-s|--shell]}} {{pad/naar/shell}} {{pad/naar/image.sif}}`

- Toon de help:

`apptainer shell {{[-h|--help]}}`
