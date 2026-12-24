# az storage queue

> Beheer opslagwachtrijen in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/queue>.

- Maak een wachtrij aan:

`az storage queue create --account-name {{storage_account_naam}} {{[-n|--name]}} {{wachtrij_naam}} --metadata {{wachtrij_metadata}}`

- Genereer een shared access signature voor de wachtrij:

`az storage queue generate-sas --account-name {{storage_account_naam}} {{[-n|--name]}} {{wachtrij_naam}} --permissions {{wachtrij_machtigingen}} --expiry {{vervaldatum}} --https-only`

- Toon wachtrijen in een storage account:

`az storage queue list --prefix {{filter_voorvoegsel}} --account-name {{storage_account_naam}}`

- Verwijder de opgegeven wachtrij en alle berichten erin:

`az storage queue delete --account-name {{storage_account_naam}} {{[-n|--name]}} {{wachtrij_naam}} --fail-not-exist`
