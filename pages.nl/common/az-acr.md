# az acr

> Beheer private registries met Azure Container Registries.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/acr>.

- Maak een beheerd containerregister aan:

`az acr create {{[-n|--name]}} {{registry_naam}} {{[-g|--resource-group]}} {{resourcegroep}} --sku {{sku}}`

- Log in bij een register:

`az acr login {{[-n|--name]}} {{registry_naam}}`

- Tag een lokale image voor ACR:

`docker tag {{image_naam}} {{registry_naam}}.azurecr.io/{{image_naam}}:{{tag}}`

- Push een image naar een register:

`docker push {{registry_naam}}.azurecr.io/{{image_naam}}:{{tag}}`

- Pull een image uit een register:

`docker pull {{registry_naam}}.azurecr.io/{{image_naam}}:{{tag}}`

- Verwijder een image uit een register:

`az acr repository delete {{[-n|--name]}} {{registry_naam}} --repository {{image_naam}}:{{tag}}`

- Verwijder een beheerd containerregister:

`az acr delete {{[-n|--name]}} {{registry_naam}} {{[-g|--resource-group]}} {{resourcegroep}} {{[-y|--yes]}}`

- Toon images binnen een register:

`az acr repository list {{[-n|--name]}} {{registry_naam}} --output table`
