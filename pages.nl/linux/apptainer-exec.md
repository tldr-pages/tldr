# apptainer exec

> Voer een commando uit binnen een Apptainer-container.
> Zie ook: `apptainer run`, `apptainer shell`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_exec.html>.

- Voer een commando uit in een container:

`apptainer exec {{pad/naar/image.sif}} {{commando}}`

- Voer een commando met argumenten uit:

`apptainer exec {{pad/naar/image.sif}} {{commando}} {{arg1 arg2 ...}}`

- Voer een commando uit met een bind mount van host naar container:

`apptainer exec {{[-B|--bind]}} {{pad/naar/bron}}:{{pad/naar/bestemming}} {{pad/naar/image.sif}} {{commando}}`

- Voer een commando uit met omgevingsvariabelen:

`apptainer exec --env {{variabele}}={{waarde}} {{pad/naar/image.sif}} {{commando}}`

- Voer een commando uit in volledig geïsoleerde modus (afgeschermd bestandssysteem, PID, IPC en schone omgeving):

`apptainer exec {{[-C|--containall]}} {{pad/naar/image.sif}} {{commando}}`

- Voer een commando uit met een beschrijfbare tijdelijke bestandssysteem-overlay:

`apptainer exec --writable-tmpfs {{pad/naar/image.sif}} {{commando}}`

- Voer een commando uit met NVIDIA GPU-ondersteuning:

`apptainer exec --nv {{pad/naar/image.sif}} {{commando}}`

- Toon de help:

`apptainer exec {{[-h|--help]}}`
