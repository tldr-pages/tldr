# conda compare

> Vergelijk pakketten tussen conda-omgevingen.
> Meer informatie: <https://docs.conda.io/projects/conda/en/stable/commands/compare.html>.

- Vergelijk pakketten in de huidige map met pakketten uit het bestand `file.yml`:

`conda compare file.yml`

- Vergelijk pakketten in de omgeving met de naam `myenv` met pakketten uit het bestand `file.yml`:

`conda compare {{[-n|--name]}} myenv {{pad/naar/bestand.yml}}`

- Vergelijk pakketten in de omgeving `myenv` op een eigen pad (d.w.z. prefix) met pakketten uit het bestand `file.yml`:

`conda compare {{[-p|--prefix]}} {{pad/naar/myenv}} {{pad/naar/bestand.yml}}`

- Toon de help:

`conda compare {{[-h|--help]}}`
