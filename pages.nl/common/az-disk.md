# az disk

> Beheer Azure Managed Disks.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/disk>.

- Maak een managed disk aan:

`az disk create {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{disk_naam}} {{[-z|--size-gb]}} {{grootte_in_gb}}`

- Toon managed disks in een resourcegroep:

`az disk list {{[-g|--resource-group]}} {{resourcegroep}}`

- Verwijder een managed disk:

`az disk delete {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{disk_naam}}`

- Geef lees- of schrijftoegang tot een managed disk (voor export):

`az disk grant-access {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{disk_naam}} {{[--access|--access-level]}} {{Read|Write}} --duration-in-seconds {{seconden}}`

- Werk de schijfgrootte bij:

`az disk update {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{disk_naam}} {{[-z|--size-gb]}} {{nieuwe_grootte_in_gb}}`
