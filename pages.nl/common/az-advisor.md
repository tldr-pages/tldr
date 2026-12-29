# az advisor

> Beheer informatie over Azure-abonnementen.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/advisor>.

- Toon de Azure Advisor-configuratie voor het gehele abonnement:

`az advisor configuration list`

- Toon de Azure Advisor-configuratie voor het opgegeven abonnement of de opgegeven resourcegroep:

`az advisor configuration show {{[-g|--resource-group]}} {{resourcegroep}}`

- Toon Azure Advisor-aanbevelingen:

`az advisor recommendation list`

- Schakel Azure Advisor-aanbevelingen in:

`az advisor recommendation enable {{[-g|--resource-group]}} {{resourcegroep}}`

- Schakel Azure Advisor-aanbevelingen uit:

`az advisor recommendation disable {{[-g|--resource-group]}} {{resourcegroep}}`
