# az storage account

> Beheer storage accounts in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/account>.

- Maak een storage account aan:

`az storage account create {{[-n|--name]}} {{storage_account_naam}} {{[-g|--resource-group]}} {{azure_resourcegroep}} --location {{azure_locatie}} --sku {{storage_account_sku}}`

- Genereer een shared access signature voor een specifiek storage account:

`az storage account generate-sas --account-name {{storage_account_naam}} {{[-n|--name]}} {{account_naam}} --permissions {{sas_machtigingen}} --expiry {{vervaldatum}} --services {{storage_services}} --resource-types {{resourcetypen}}`

- Toon storage accounts:

`az storage account list {{[-g|--resource-group]}} {{azure_resourcegroep}}`

- Verwijder een specifiek storage account:

`az storage account delete {{[-n|--name]}} {{storage_account_naam}} {{[-g|--resource-group]}} {{azure_resourcegroep}}`
