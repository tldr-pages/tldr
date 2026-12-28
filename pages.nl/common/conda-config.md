# conda config

> Wijzig configuratiewaarden in `.condarc`.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/config.html>.

- Toon alle configuratiewaarden:

`conda config --show`

- Toon de huidige waarde van een configuratie-optie:

`conda config --show {{configuratie_optie}}`

- Stel een configuratiewaarde in:

`conda config --set {{sleutel}} {{waarde}}`

- Verwijder een configuratiewaarde:

`conda config --remove {{sleutel}} {{waarde}}`

- Voeg een waarde achteraan toe aan een bestaande lijst van een configuratiesleutel:

`conda config --append {{sleutel}} {{waarde}}`

- Voeg een waarde vooraan toe aan een bestaande lijst van een configuratiesleutel:

`conda config --prepend {{sleutel}} {{waarde}}`

- Beschrijf de opgegeven configuratie-optie:

`conda config --describe {{configuratie_optie}}`
