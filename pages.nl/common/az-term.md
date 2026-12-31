# az term

> Beheer de marketplace-overeenkomst met marketplaceordering.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/term>.

- Toon de marketplace-voorwaarden:

`az term show --product "{{product_identifier}}" --plan "{{plan_identifier}}" --publisher "{{uitgever_identifier}}"`

- Accepteer de marketplace-voorwaarden:

`az term accept --product "{{product_identifier}}" --plan "{{plan_identifier}}" --publisher "{{uitgever_identifier}}"`
