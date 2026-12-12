# poetry remove

> Verwijder een pakket uit de afhankelijkheden van het project.
> Meer informatie: <https://python-poetry.org/docs/cli/#remove>.

- Verwijder een of meer pakketten uit de afhankelijkheden van het project:

`poetry remove {{pakket1 pakket2 ...}}`

- Verwijder een pakket uit de ontwikkelafhankelijkheden:

`poetry remove {{pakket}} {{[-D|--dev]}}`

- Verwijder een pakket uit een specifieke afhankelijkheidsgroep:

`poetry remove {{pakket}} {{[-G|--group]}} {{groepsnaam}}`

- Simuleer het verwijderen van een pakket zonder wijzigingen aan te brengen:

`poetry remove {{pakket}} --dry-run`

- Werk alleen het lockbestand bij, zonder het pakket uit de omgeving te verwijderen:

`poetry remove {{pakket}} --lock`
