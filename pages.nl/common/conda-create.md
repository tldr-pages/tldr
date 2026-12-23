# conda create

> Maak nieuwe conda-omgevingen aan.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/create.html>.

- Maak een nieuwe omgeving met de naam `py39` aan, installeer daarin Python 3.9, NumPy v1.11 of hoger en de nieuwste stabiele versie van SciPy. Antwoord ja op alle bevestigingen:

`conda create {{[-y|--yes]}} {{[-n|--name]}} py39 python=3.9 "numpy>=1.11" scipy`

- Maak een nieuwe omgeving met de naam `myenv` aan en installeer pakketten uit bestanden:

`conda create {{[-n|--name]}} myenv --file {{bestand1.yml}} --file {{bestand2.yml}}`

- Maak een nieuwe omgeving aan op een eigen pad (d.w.z. prefix):

`conda create {{[-p|--prefix]}} {{pad/naar/myenv}}`

- Maak een exacte kopie van een omgeving met de naam `py39`:

`conda create --clone py39 {{[-n|--name]}} {{py39-kopie}}`

- Toon de help:

`conda create {{[-h|--help]}}`
