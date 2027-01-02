# azcopy

> Kopieer gegevens van en naar Azure Storage.
> Zie ook: `az storage`.
> Meer informatie: <https://learn.microsoft.com/azure/storage/common/storage-use-azcopy-v10#list-of-commands>.

- Log in bij een Azure Tenant:

`azcopy login`

- Upload een lokaal bestand:

`azcopy {{[c|copy]}} '{{pad/naar/bronbestand}}' 'https://{{storage_account_naam}}.blob.core.windows.net/{{container_naam}}/{{blob_naam}}'`

- Upload bestanden met de extensies `.txt` en `.jpg`:

`azcopy {{[c|copy]}} '{{pad/naar/bronmap}}' 'https://{{storage_account_naam}}.blob.core.windows.net/{{container_naam}}' --include-pattern '*.txt;*.jpg'`

- Kopieer een container direct tussen twee Azure storage accounts:

`azcopy {{[c|copy]}} 'https://{{bron_storage_account_naam}}.blob.core.windows.net/{{container_naam}}' 'https://{{doel_storage_account_naam}}.blob.core.windows.net/{{container_naam}}'`

- Synchroniseer een lokale map en verwijder bestanden in de bestemming als ze niet meer in de bron bestaan:

`azcopy {{[s|sync]}} '{{pad/naar/bronmap}}' 'https://{{storage_account_naam}}.blob.core.windows.net/{{container_naam}}' --delete-destination true`

- Toon de help:

`azcopy {{[-h|--help]}}`
