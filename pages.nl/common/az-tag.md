# az tag

> Beheer tags op een resource.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/tag>.

- Maak een tagwaarde aan:

`az tag add-value {{[-n|--name]}} {{tag_naam}} --value {{tag_waarde}}`

- Maak een tag aan in het abonnement:

`az tag create {{[-n|--name]}} {{tag_naam}}`

- Verwijder een tag uit het abonnement:

`az tag delete {{[-n|--name]}} {{tag_naam}}`

- Toon alle tags van een abonnement:

`az tag list --resource-id /subscriptions/{{abonnement_id}}`

- Verwijder een tagwaarde voor een specifieke tagnaam:

`az tag remove-value {{[-n|--name]}} {{tag_naam}} --value {{tag_waarde}}`
