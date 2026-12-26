# poetry export

> Exporteer het lockbestand van Poetry naar andere formaten.
> Geleverd door de Export Poetry Plugin.
> Meer informatie: <https://github.com/python-poetry/poetry-plugin-export#usage>.

- Exporteer afhankelijkheden naar een `requirements.txt`-bestand:

`poetry export {{[-o|--output]}} {{requirements.txt}}`

- Exporteer afhankelijkheden inclusief ontwikkelafhankelijkheden:

`poetry export {{[-o|--output]}} {{requirements-dev.txt}} --dev`

- Exporteer afhankelijkheden zonder hashes:

`poetry export {{[-o|--output]}} {{requirements.txt}} --without-hashes`

- Exporteer afhankelijkheden voor een specifiek formaat:

`poetry export {{[-o|--output]}} {{requirements.txt}} {{[-f|--format]}} {{requirements.txt}}`

- Exporteer alleen specifieke afhankelijkheidsgroepen:

`poetry export {{[-o|--output]}} {{requirements.txt}} --only {{main}}`

- Toon de help:

`poetry export {{[-h|--help]}}`
