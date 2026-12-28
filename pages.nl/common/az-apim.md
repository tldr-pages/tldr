# az apim

> Beheer Azure API Management-services.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/apim>.

- Toon API Management-services binnen een resourcegroep:

`az apim list {{[-g|--resource-group]}} {{resourcegroep}}`

- Maak een API Management-serviceinstantie aan:

`az apim create {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} --publisher-email {{e-mail}} --publisher-name {{naam}}`

- Verwijder een API Management-service:

`az apim delete {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Toon details van een API Management-serviceinstantie:

`az apim show {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Werk een API Management-serviceinstantie bij:

`az apim update {{[-n|--name]}} {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`
