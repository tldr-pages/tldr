# exo iam

> Beheer de Exoscale IAM-service.
> Meer informatie: <https://community.exoscale.com/product/iam/>.

- Toon alle IAM-rollen:

`exo iam role list`

- Maak een nieuwe API-sleutel aan:

`exo iam api-key create {{api_sleutel_naam}} {{iam_rol_naam}}`

- Maak een nieuwe IAM-rol aan:

`cat {{pad/naar/policy.json}} | exo iam role create {{iam_rol_naam}} --editable --policy -`

- Toon de policy van een bestaande IAM-rol:

`exo iam role show {{iam_rol_naam}} --policy {{[-O|--output-format]}} {{json}} | jq .`

- Werk de standaard organisatiepolicy bij (de standaard organisatiepolicy wordt toegepast op alle API-sleutels binnen de organisatie):

`cat {{pad/naar/policy.json}} | exo iam org-policy update -`
