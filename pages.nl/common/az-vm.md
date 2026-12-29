# az vm

> Beheer virtuele machines in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/vm>.

- Toon een tabel met beschikbare Virtual Machines:

`az vm list --output table`

- Maak een virtuele machine aan met de standaard Ubuntu-image en genereer SSH-sleutels:

`az vm create {{[-g|--resource-group]}} {{rg}} {{[-n|--name]}} {{vm_naam}} --image {{UbuntuLTS}} --admin-user {{azureuser}} --generate-ssh-keys`

- Stop een Virtual Machine:

`az vm stop {{[-g|--resource-group]}} {{rg}} {{[-n|--name]}} {{vm_naam}}`

- Deallocate een Virtual Machine:

`az vm deallocate {{[-g|--resource-group]}} {{rg}} {{[-n|--name]}} {{vm_naam}}`

- Start een Virtual Machine:

`az vm start {{[-g|--resource-group]}} {{rg}} {{[-n|--name]}} {{vm_naam}}`

- Herstart een Virtual Machine:

`az vm restart {{[-g|--resource-group]}} {{rg}} {{[-n|--name]}} {{vm_naam}}`

- Toon VM-images die beschikbaar zijn in de Azure Marketplace:

`az vm image list`
