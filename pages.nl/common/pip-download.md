# pip download

> Download Python-pakketten zonder ze te installeren.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_download/>.

- Download een pakket-wheel of bronarchief naar de huidige map:

`pip download {{pakket}}`

- Download een specifieke versie van een pakket:

`pip download {{pakket}}=={{versie}}`

- Download een pakket en de afhankelijkheden ervan naar een specifieke map:

`pip download {{pakket}} {{[-d|--dest]}} {{pad/naar/map}}`

- Download een pakket voor een specifiek platform en een specifieke Python-versie:

`pip download {{pakket}} --only-binary :all: --platform {{platform}} --python-version {{versie}}`

- Download een pakket van een specifieke index-URL:

`pip download {{pakket}} {{[-i|--index-url]}} {{url}}`
