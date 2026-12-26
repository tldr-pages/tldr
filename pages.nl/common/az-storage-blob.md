# az storage blob

> Beheer blob-opslagcontainers en -objecten in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/storage/blob>.

- Download een blob naar een bestandspad met opgave van een bron-container:

`az storage blob download --account-name {{account_naam}} --account-key {{account_sleutel}} {{[-c|--container-name]}} {{container_naam}} {{[-n|--name]}} {{blob_naam}} {{[-f|--file]}} {{pad/naar/bestand}}`

- Download blobs recursief uit een blob-container:

`az storage blob download-batch --account-name {{account_naam}} --account-key {{account_sleutel}} {{[-s|--source]}} {{container_naam}} --pattern {{bestandsnaam_regex}} {{[-d|--destination]}} {{pad/naar/doel}}`

- Upload een lokaal bestand naar blob-opslag:

`az storage blob upload --account-name {{account_naam}} --account-key {{account_sleutel}} {{[-c|--container-name]}} {{container_naam}} {{[-n|--name]}} {{blob_naam}} {{[-f|--file]}} {{pad/naar/bestand}}`

- Verwijder een blob-object:

`az storage blob delete --account-name {{account_naam}} --account-key {{account_sleutel}} {{[-c|--container-name]}} {{container_naam}} {{[-n|--name]}} {{blob_naam}}`

- Genereer een shared access signature voor een blob:

`az storage blob generate-sas --account-name {{account_naam}} --account-key {{account_sleutel}} {{[-c|--container-name]}} {{container_naam}} {{[-n|--name]}} {{blob_naam}} --permissions {{machtigingenset}} --expiry {{Y-m-d'T'H:M'Z'}} --https-only`
