# az storage container

> Beheer blob-opslagcontainers in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/container>.

- Maak een container aan in een storage account:

`az storage container create --account-name {{storage_account_naam}} {{[-n|--name]}} {{container_naam}} --public-access {{access_niveau}} --fail-on-exist`

- Genereer een shared access signature voor de container:

`az storage container generate-sas --account-name {{storage_account_naam}} {{[-n|--name]}} {{container_naam}} --permissions {{sas_machtigingen}} --expiry {{vervaldatum}} --https-only`

- Toon containers in een storage account:

`az storage container list --account-name {{storage_account_naam}} --prefix {{filter_voorvoegsel}}`

- Markeer de opgegeven container voor verwijdering:

`az storage container delete --account-name {{storage_account_naam}} {{[-n|--name]}} {{container_naam}} --fail-not-exist`
