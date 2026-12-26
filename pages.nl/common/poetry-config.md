# poetry config

> Bewerk de configuratie-instellingen en repositories van Poetry.
> Meer informatie: <https://python-poetry.org/docs/cli/#config>.

- Toon de huidige configuratie:

`poetry config --list`

- Verwijder een eerder ingestelde instelling:

`poetry config {{configuratiesleutel}} --unset`

- Bekijk de waarde van een specifieke instelling:

`poetry config {{configuratiesleutel}}`

- Wijzig of voeg een nieuwe configuratie-instelling toe door een waarde na de naam van de instelling op te geven:

`poetry config {{configuratiesleutel}} {{configuratiewaarde}}`

- Migreer verouderde configuratie-instellingen:

`poetry config --migrate`

- Stel instellingen die specifiek zijn voor een project in of haal ze op:

`poetry config --local`
