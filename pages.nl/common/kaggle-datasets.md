# kaggle datasets

> Beheer Kaggle-datasets.
> Meer informatie: <https://github.com/Kaggle/kaggle-api/blob/main/docs/README.md#datasets>.

- Toon alle datasets van een gebruiker of organisatie:

`kaggle {{[d|datasets]}} list --user {{gebruikersnaam}}`

- Zoek een dataset op naam:

`kaggle {{[d|datasets]}} list {{[-s|--search]}} "{{dataset_naam}}"`

- Download een dataset:

`kaggle {{[d|datasets]}} download "{{dataset_naam}}"`

- Maak een openbare dataset aan:

`kaggle {{[d|datasets]}} create {{[-p|--path]}} {{pad/naar/dataset}} {{[-u|--public]}}`

- Download de metadata van een dataset:

`kaggle {{[d|datasets]}} metadata {{dataset_naam}}`

- Initialiseer de metadata voor een dataset:

`kaggle {{[d|datasets]}} init {{[-p|--path]}} {{pad/naar/dataset}}`

- Verwijder een dataset:

`kaggle {{[d|datasets]}} delete {{dataset_naam}}`
