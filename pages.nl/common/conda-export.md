# conda export

> Exporteer omgevingsdetails.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/export.html>.

- Exporteer de details van de huidige omgeving naar `stdout`:

`conda export`

- Exporteer de details van de huidige omgeving naar een `YAML`-bestand:

`conda export {{[-f|--file]}} {{pad/naar/omgeving.yaml}}`

- Exporteer details in een specifiek formaat:

`conda export --format {{environment-json|environment-yaml|explicit|json|reqs|requirements|txt|yaml|yml}}`

- Richt je op een omgeving via de naam:

`conda export {{[-n|--name]}} {{omgevingsnaam}}`

- Richt je op een omgeving via het pad:

`conda export {{[-p|--prefix]}} {{pad/naar/omgeving}}`

- Neem een specifiek kanaal mee:

`conda export {{[-c|--channel]}} {{kanaalnaam}}`
