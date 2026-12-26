# az lock

> Beheer Azure-vergrendelingen.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/lock>.

- Maak een alleen-lezen vergrendeling op abonnementsniveau aan:

`az lock create {{[-n|--name]}} {{vergrendeling_naam}} {{[-t|--lock-type]}} ReadOnly`

- Maak een alleen-lezen vergrendeling op resourcegroepniveau aan:

`az lock create {{[-n|--name]}} {{vergrendeling_naam}} {{[-g|--resource-group]}} {{groep_naam}} {{[-t|--lock-type]}} ReadOnly`

- Verwijder een vergrendeling op abonnementsniveau:

`az lock delete {{[-n|--name]}} {{vergrendeling_naam}}`

- Verwijder een vergrendeling op resourcegroepniveau:

`az lock delete {{[-n|--name]}} {{vergrendeling_naam}} {{[-g|--resource-group]}} {{groep_naam}}`

- Toon alle vergrendelingen op abonnementsniveau:

`az lock list`

- Toon een vergrendeling op abonnementsniveau met een specifieke naam:

`az lock show {{[-n|--name]}} {{vergrendeling_naam}}`
