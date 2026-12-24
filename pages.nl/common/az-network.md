# az network

> Beheer Azure Network-resources.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/network>.

- Toon netwerkresources in een regio die gebruikt worden voor een abonnementsquotum:

`az network list-usages`

- Toon alle virtuele netwerken in een abonnement:

`az network vnet list`

- Maak een virtueel netwerk aan:

`az network vnet create --address-prefixes {{10.0.0.0/16}} {{[-n|--name]}} {{vnet}} {{[-g|--resource-group]}} {{groep_naam}} --subnet-name {{subnet}} --subnet-prefixes {{10.0.0.0/24}}`

- Schakel versneld netwerken in voor een netwerkinterfacekaart:

`az network nic update --accelerated-networking true {{[-n|--name]}} {{nic}} {{[-g|--resource-group]}} {{resourcegroep}}`
