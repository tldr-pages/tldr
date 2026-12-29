# az group

> Beheer resourcegroepen en sjabloondeployments.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/group>.

- Maak een nieuwe resourcegroep aan:

`az group create {{[-n|--name]}} {{naam}} {{[-l|--location]}} {{locatie}}`

- Controleer of een resourcegroep bestaat:

`az group exists {{[-n|--name]}} {{naam}}`

- Verwijder een resourcegroep:

`az group delete {{[-n|--name]}} {{naam}}`

- Wacht tot aan een voorwaarde van de resourcegroep is voldaan:

`az group wait {{[-n|--name]}} {{naam}} --{{created|deleted|exists|updated}}`
