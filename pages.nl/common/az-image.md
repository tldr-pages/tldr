# az image

> Beheer aangepaste Virtual Machine-images in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/image>.

- Toon de aangepaste images onder een resourcegroep:

`az image list {{[-g|--resource-group]}} {{resourcegroep}}`

- Maak een aangepaste image aan van managed disks of snapshots:

`az image create {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}} --os-type {{windows|linux}} --source {{os_disk_bron}}`

- Verwijder een aangepaste image:

`az image delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Toon details van een aangepaste image:

`az image show {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Werk aangepaste images bij:

`az image update {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} --set {{property=value}}`
