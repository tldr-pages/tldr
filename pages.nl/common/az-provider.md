# az provider

> Beheer resourceproviders.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/provider>.

- Registreer een provider:

`az provider register {{[-n|--namespace]}} {{Microsoft.PolicyInsights}}`

- Deregistreer een provider:

`az provider unregister {{[-n|--namespace]}} {{Microsoft.Automation}}`

- Toon alle providers voor een abonnement:

`az provider list`

- Toon informatie over een specifieke provider:

`az provider show {{[-n|--namespace]}} {{Microsoft.Storage}}`

- Toon alle resourcetypen voor een specifieke provider:

`az provider list --query "[?namespace=='{{Microsoft.Network}}'].resourceTypes[].resourceType"`
