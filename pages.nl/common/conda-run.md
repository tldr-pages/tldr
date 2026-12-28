# conda run

> Voer een uitvoerbaar commando uit in een conda-omgeving.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/run.html>.

- Voer een commando uit in de momenteel actieve omgeving:

`conda run {{commando}}`

- Richt je op een omgeving via de naam:

`conda run {{[-n|--name]}} {{omgevingsnaam}} {{commando}}`

- Richt je op een omgeving via het pad (d.w.z. prefix):

`conda run {{[-p|--prefix]}} {{pad/naar/omgeving}} {{commando}}`
