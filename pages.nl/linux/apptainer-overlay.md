# apptainer overlay

> Beheer beschrijfbare EXT3-overlay-images voor Apptainer-containers.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_overlay.html>.

- Voeg een beschrijfbare overlay toe aan een bestaande SIF-image:

`apptainer overlay create {{[-s|--size]}} {{grootte}} {{pad/naar/image.sif}}`

- Maak een zelfstandige beschrijfbare EXT3-overlay-image aan:

`apptainer overlay create {{[-s|--size]}} {{grootte}} {{pad/naar/overlay.img}}`

- Maak een sparse overlay-image aan:

`apptainer overlay create {{[-s|--size]}} {{grootte}} {{[-S|--sparse]}} {{pad/naar/overlay.img}}`

- Maak een overlay aan voor gebruik met fakeroot:

`apptainer overlay create {{[-f|--fakeroot]}} {{[-s|--size]}} {{grootte}} {{pad/naar/overlay.img}}`

- Maak een overlay aan met een specifieke map in de indeling:

`apptainer overlay create --create-dir {{pad/naar/map}} {{pad/naar/overlay.img}}`

- Toon de help:

`apptainer overlay {{[-h|--help]}}`
