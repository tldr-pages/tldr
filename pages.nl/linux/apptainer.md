# apptainer

> Beheer containers voor HPC en wetenschappelijk rekenwerk.
> Sommige subcommando's zoals `build`, `pull`, `push`, enz. hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://apptainer.org/docs/user/main/cli.html>.

- Download een container van Docker Hub:

`apptainer pull {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Download een container uit de Container Library:

`apptainer pull {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Bouw een container vanuit een definitiebestand:

`apptainer build {{pad/naar/image.sif}} {{pad/naar/definitie.def}}`

- Start een interactieve shell in een container:

`apptainer shell {{pad/naar/image.sif}}`

- Voer een commando uit in een container:

`apptainer exec {{pad/naar/image.sif}} {{commando}}`

- Voer het standaard runscript van een container uit:

`apptainer run {{pad/naar/image.sif}}`

- Bekijk de metadata van een container:

`apptainer inspect {{pad/naar/image.sif}}`

- Toon de help:

`apptainer {{[-h|--help]}}`
