# poetry sync

> Synchroniseer de omgeving van je project met het bestand `poetry.lock`.
> Meer informatie: <https://python-poetry.org/docs/cli/#sync>.

- Synchroniseer de omgeving van je project met het bestand `poetry.lock`:

`poetry sync`

- Sluit een of meer afhankelijkheidsgroepen uit van de installatie:

`poetry sync --without {{test|docs|...}}`

- Selecteer optionele afhankelijkheidsgroepen:

`poetry sync --with {{test|docs|...}}`

- Installeer alle afhankelijkheidsgroepen, inclusief optionele groepen:

`poetry sync --all-groups`

- Installeer specifieke afhankelijkheidsgroepen:

`poetry sync --only {{test|docs|...}}`

- Installeer het project zonder afhankelijkheden:

`poetry sync --only-root`

- Geef op welke extra's moeten worden geïnstalleerd:

`poetry sync {{[-E|--extras]}}`

- Sla de standaardinstallatie van het pakket voor je project over:

`poetry sync --no-root`
