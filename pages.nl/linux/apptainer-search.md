# apptainer search

> Zoek in een Container Library naar containerimages.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_search.html>.

- Zoek naar containerimages die overeenkomen met een zoekopdracht:

`apptainer search {{zoekopdracht}}`

- Zoek naar containerimages voor een specifieke architectuur:

`apptainer search --arch {{amd64|arm64|386|ppc64le|s390x}} {{zoekopdracht}}`

- Zoek alleen naar ondertekende containerimages:

`apptainer search --signed {{zoekopdracht}}`

- Zoek in een specifieke Container Library:

`apptainer search --library {{library_url}} {{zoekopdracht}}`

- Toon de help:

`apptainer search {{[-h|--help]}}`
