# poetry publish

> Publiceer een pakket naar een externe repository.
> Meer informatie: <https://python-poetry.org/docs/cli/#publish>.

- Publiceer het huidige pakket naar PyPI:

`poetry publish`

- Bouw het pakket voordat het wordt gepubliceerd:

`poetry publish --build`

- Publiceer naar een specifieke repository:

`poetry publish {{[-r|--repository]}} {{repositorynaam}}`

- Publiceer met specifieke inloggegevens:

`poetry publish {{[-u|--username]}} {{username}} {{[-p|--password]}} {{password}}`

- Simuleer het publiceren van het huidige pakket zonder het daadwerkelijk te publiceren:

`poetry publish --dry-run`

- Sla bestanden over die al in de repository bestaan:

`poetry publish --skip-existing`
