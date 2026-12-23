# conda activate

> Activeer een conda-omgeving.
> Zie ook: `conda deactivate`.
> Meer informatie: <https://docs.conda.io/projects/conda/en/stable/dev-guide/deep-dives/activation.html>.

- Activeer een bestaande omgeving met de naam `myenv`:

`conda activate myenv`

- Activeer een bestaande omgeving op een eigen pad:

`conda activate {{pad/naar/myenv}}`

- Stapel de omgeving `myenv` op een vorige omgeving, zodat bibliotheken/commando's/variabelen van beide toegankelijk zijn:

`conda activate --stack myenv`

- Start een schone omgeving `myenv` zonder te stapelen, zodat bibliotheken/commando's/variabelen van de vorige omgeving niet toegankelijk zijn:

`conda activate --no-stack myenv`

- Toon de help:

`conda activate {{[-h|--help]}}`
