# az aks

> Beheer Azure Kubernetes Service (AKS)-clusters.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/aks>.

- Toon AKS-clusters:

`az aks list {{[-g|--resource-group]}} {{resourcegroep}}`

- Maak een nieuw AKS-cluster aan:

`az aks create {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}} {{[-c|--node-count]}} {{aantal}} --node-vm-size {{grootte}}`

- Verwijder een AKS-cluster:

`az aks delete {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}}`

- Haal de toegangsgegevens van een AKS-cluster op:

`az aks get-credentials {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}}`

- Toon de beschikbare upgradeversies voor een AKS-cluster:

`az aks get-upgrades {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{naam}}`
