# az cognitiveservices

> Beheer Azure Cognitive Services-accounts.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/cognitiveservices>.

- Maak een API Cognitive Services-account aan in een specifieke locatie zonder bevestiging:

`az cognitiveservices account create {{[-n|--name]}} {{account_naam}} {{[-g|--resource-group]}} {{resourcegroep}} --kind {{api_naam}} {{[-l|--location]}} {{locatie}} --sku {{sku_naam}} --yes`

- Toon het gebruik voor een Azure Cognitive Services-account:

`az cognitiveservices account list-usage {{[-n|--name]}} {{account_naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Maak een deployment aan voor een Azure Cognitive Services-account:

`az cognitiveservices account deployment create {{[-n|--name]}} {{account_naam}} {{[-g|--resource-group]}} {{resourcegroep}} --deployment-name {{deploy_naam}} --model-name {{model_naam}} --model-version "{{model_versie}}" --model-format {{formaat_naam}}`

- Maak een commitment plan aan voor een Azure Cognitive Services-account:

`az cognitiveservices account commitment-plan create {{[-n|--name]}} {{account_naam}} {{[-g|--resource-group]}} {{resourcegroep}} --commitment-plan-name "{{plan_naam}}" --hosting-model "{{hosting_model}}" --plan-type "{{plan_type}}" --auto-renew {{false|true}}`

- Verwijder een commitment plan van een Azure Cognitive Services-account:

`az cognitiveservices account commitment-plan delete {{[-g|--resource-group]}} {{resourcegroep}} {{[-n|--name]}} {{account_naam}} --commitment-plan-name "{{plan_naam}}"`
