# az account

> Beheer informatie over Azure-abonnementen.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/account>.

- Toon alle abonnementen van het ingelogde account:

`az account list`

- Stel een `subscription` in als het momenteel actieve abonnement:

`az account set {{[-s|--subscription]}} {{abonnement_id}}`

- Toon ondersteunde regio's voor het momenteel actieve abonnement:

`az account list-locations`

- Toon een toegangstoken voor gebruik met de `MS Graph API`:

`az account get-access-token --resource-type {{ms-graph}}`

- Toon details van het momenteel actieve abonnement in een specifiek formaat:

`az account show {{[-o|--output]}} {{json|tsv|table|yaml}}`
