# conda remove

> Verwijder pakketten uit een conda-omgeving.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/remove.html>.

- Verwijder `scipy` uit de momenteel actieve omgeving:

`conda remove scipy`

- Verwijder een lijst met pakketten uit de opgegeven omgeving:

`conda remove {{[-n|--name]}} {{omgevingsnaam}} {{pakket1 pakket2 ...}}`

- Verwijder alle pakketten en de omgeving zelf:

`conda remove {{[-n|--name]}} {{omgevingsnaam}} --all`

- Verwijder alle pakketten, maar behoud de omgeving:

`conda remove {{[-n|--name]}} {{omgevingsnaam}} --all --keep-env`
