# conda update

> Werk pakketten bij binnen een conda-omgeving, inclusief conda zelf.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/update.html>.

- Werk alle pakketten in de huidige omgeving bij:

`conda update {{[--all|--update-all]}}`

- Werk een specifiek pakket in de huidige omgeving bij:

`conda update {{pakketnaam}}`

- Werk conda zelf bij in de basisomgeving:

`conda update {{[-n|--name]}} base conda`

- Werk pakketten bij en negeer vastgezette pakketten:

`conda update --no-pin`

- Werk pakketten bij in offline-modus:

`conda update --offline`
