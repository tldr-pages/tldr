# az logicapp

> Beheer Logic Apps in Azure Cloud Services.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/logicapp>.

- Maak een logic app aan:

`az logicapp create {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} {{[-s|--storage-account]}} {{storage_account}}`

- Verwijder een logic app:

`az logicapp delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Toon logic apps:

`az logicapp list {{[-g|--resource-group]}} {{resourcegroep}}`

- Herstart een logic app:

`az logicapp restart {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Start een logic app:

`az logicapp start {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Stop een logic app:

`az logicapp stop {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`
