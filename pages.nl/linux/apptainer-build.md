# apptainer build

> Bouw Apptainer-containerimages.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_build.html>.

- Bouw een container vanuit een definitiebestand:

`apptainer build {{pad/naar/image.sif}} {{pad/naar/definitie.def}}`

- Bouw een container vanuit Docker Hub:

`apptainer build {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Bouw een container vanuit de Container Library:

`apptainer build {{pad/naar/image.sif}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Bouw een beschrijfbare sandbox-map in plaats van een imagebestand:

`apptainer build {{[-s|--sandbox]}} {{pad/naar/map}} docker://{{image}}:{{tag}}`

- Bouw een container zonder de cache te gebruiken:

`apptainer build --disable-cache {{pad/naar/image.sif}} docker://{{image}}:{{tag}}`

- Forceer het overschrijven van een bestaand imagebestand:

`apptainer build {{[-F|--force]}} {{pad/naar/image.sif}} {{pad/naar/definitie.def}}`

- Bouw met fakeroot voor builds zonder privileges:

`apptainer build {{[-f|--fakeroot]}} {{pad/naar/image.sif}} {{pad/naar/definitie.def}}`

- Toon de help:

`apptainer build {{[-h|--help]}}`
