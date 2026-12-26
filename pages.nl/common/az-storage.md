# az storage

> Beheer Azure Cloud Storage-resources.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage>.

- Maak een storage account aan met opgave van een locatie:

`az storage account create {{[-g|--resource-group]}} {{groep_naam}} {{[-n|--name]}} {{account_naam}} {{[-l|--location]}} {{locatie}} --sku {{account_sku}}`

- Toon alle storage accounts in een resourcegroep:

`az storage account list {{[-g|--resource-group]}} {{groep_naam}}`

- Toon de toegangssleutels van een storage account:

`az storage account keys list {{[-g|--resource-group]}} {{groep_naam}} {{[-n|--name]}} {{account_naam}}`

- Verwijder een storage account:

`az storage account delete {{[-g|--resource-group]}} {{groep_naam}} {{[-n|--name]}} {{account_naam}}`

- Werk de instelling voor de minimale TLS-versie van een storage account bij:

`az storage account update --min-tls-version {{TLS1_0|TLS1_1|TLS1_2}} {{[-g|--resource-group]}} {{groep_naam}} {{[-n|--name]}} {{account_naam}}`
