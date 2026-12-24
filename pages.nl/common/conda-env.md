# conda env

> Beheer conda-omgevingen.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/env/index.html>.

- Maak een omgeving aan vanuit een omgevingsbestand (YAML, TXT, enz.):

`conda env create {{[-f|--file]}} {{pad/naar/bestand}}`

- Verwijder een omgeving en alles erin:

`conda env remove {{[-n|--name]}} {{omgevingsnaam}}`

- Werk een omgeving bij op basis van een omgevingsbestand:

`conda env update {{[-f|--file]}} {{pad/naar/bestand}} --prune`

- Toon alle omgevingen:

`conda env list`

- Bekijk omgevingsdetails:

`conda env export`

- Toon omgevingsvariabelen:

`conda env config vars list`

- Stel omgevingsvariabelen in:

`conda env config vars set {{mijn_var}}={{waarde}}`
