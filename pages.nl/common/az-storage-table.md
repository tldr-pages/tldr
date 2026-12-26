# az storage table

> Beheer NoSQL-sleutel-waardeopslag in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/table>.

- Maak een nieuwe tabel aan in het storage account:

`az storage table create --account-name {{storage_account_naam}} {{[-n|--name]}} {{tabel_naam}} --fail-on-exist`

- Genereer een shared access signature voor de tabel:

`az storage table generate-sas --account-name {{storage_account_naam}} {{[-n|--name]}} {{tabel_naam}} --permissions {{sas_machtigingen}} --expiry {{vervaldatum}} --https-only`

- Toon tabellen in een storage account:

`az storage table list --account-name {{storage_account_naam}}`

- Verwijder de opgegeven tabel en alle gegevens erin:

`az storage table delete --account-name {{storage_account_naam}} {{[-n|--name]}} {{tabel_naam}} --fail-not-exist`
