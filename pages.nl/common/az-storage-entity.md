# az storage entity

> Beheer entiteiten in Azure Table Storage.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/entity>.

- Voeg een entiteit in een tabel in:

`az storage entity insert {{[-e|--entity]}} {{spatie_gescheiden_sleutel_waarde_paren}} {{[-t|--table-name]}} {{tabel_naam}} --account-name {{storage_account_naam}} --account-key {{storage_account_sleutel}}`

- Verwijder een bestaande entiteit uit een tabel:

`az storage entity delete --partition-key {{partitie_sleutel}} --row-key {{row_sleutel}} {{[-t|--table-name]}} {{tabel_naam}} --account-name {{storage_account_naam}} --account-key {{storage_account_sleutel}}`

- Werk een bestaande entiteit bij door de eigenschappen samen te voegen:

`az storage entity merge {{[-e|--entity]}} {{spatie_gescheiden_sleutel_waarde_paren}} {{[-t|--table-name]}} {{tabel_naam}} --account-name {{storage_account_naam}} --account-key {{storage_account_sleutel}}`

- Toon entiteiten die aan een query voldoen:

`az storage entity query --filter {{query_filter}} {{[-t|--table-name]}} {{tabel_naam}} --account-name {{storage_account_naam}} --account-key {{storage_account_sleutel}}`

- Haal een entiteit op uit de opgegeven tabel:

`az storage entity show --partition-key {{partitie_sleutel}} --row-key {{row_sleutel}} {{[-t|--table-name]}} {{tabel_naam}} --account-name {{storage_account_naam}} --account-key {{storage_account_sleutel}}`
