# az webapp

> Beheer webapplicaties die in Azure Cloud Services worden gehost.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/webapp>.

- Toon beschikbare runtimes voor een webapplicatie:

`az webapp list-runtimes {{[-os|--os-type]}} {{windows|linux}}`

- Maak een webapplicatie aan:

`az webapp up {{[-n|--name]}} {{naam}} {{[-l|--location]}} {{locatie}} {{[-r|--runtime]}} {{runtime}}`

- Toon alle webapplicaties:

`az webapp list`

- Verwijder een specifieke webapplicatie:

`az webapp delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`
