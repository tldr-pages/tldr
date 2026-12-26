# poetry update

> Werk de afhankelijkheden bij volgens het bestand `pyproject.toml`.
> Meer informatie: <https://python-poetry.org/docs/cli/#update>.

- Werk alle afhankelijkheden bij:

`poetry update`

- Werk een of meer specifieke pakketten bij:

`poetry update {{pakket1 pakket2 ...}}`

- Werk alleen het lockbestand bij, zonder de pakketten te installeren:

`poetry update --lock`

- Synchroniseer de omgeving met de vergrendelde pakketten:

`poetry update --sync`

- Werk alleen afhankelijkheden van een specifieke groep bij:

`poetry update --only {{groepsnaam}}`

- Simuleer het updateproces zonder wijzigingen aan te brengen:

`poetry update --dry-run`
