# az appconfig

> Beheer App-configuraties in Azure.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/appconfig>.

- Maak een App Configuration aan:

`az appconfig create {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{groep_naam}} {{[-l|--location]}} {{locatie}}`

- Verwijder een specifieke App Configuration:

`az appconfig delete {{[-g|--resource-group]}} {{resourcegroep_naam}} {{[-n|--name]}} {{appconfig_naam}}`

- Toon alle App Configurations onder het huidige abonnement:

`az appconfig list`

- Toon alle App Configurations onder een specifieke resourcegroep:

`az appconfig list {{[-g|--resource-group]}} {{resourcegroep_naam}}`

- Toon de eigenschappen van een App Configuration:

`az appconfig show {{[-n|--name]}} {{appconfig_naam}}`

- Werk een specifieke App Configuration bij:

`az appconfig update {{[-g|--resource-group]}} {{resourcegroep_naam}} {{[-n|--name]}} {{appconfig_naam}}`
