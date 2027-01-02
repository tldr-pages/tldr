# aws lightsail

> Beheer Amazon Lightsail-resources.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/lightsail/>.

- Toon alle virtuele private servers, oftewel instanties:

`aws lightsail get-instances`

- Toon alle bundels (instantieplannen):

`aws lightsail list-bundles`

- Toon alle beschikbare instantie-images, oftewel blueprints:

`aws lightsail list-blueprints`

- Maak een instantie aan:

`aws lightsail create-instances --instance-names {{naam}} --availability-zone {{regio}} --bundle-id {{nano_2_0}} --blueprint-id {{blueprint_id}}`

- Toon de status van een specifieke instantie:

`aws lightsail get-instance-state --instance-name {{naam}}`

- Stop een specifieke instantie:

`aws lightsail stop-instance --instance-name {{naam}}`

- Verwijder een specifieke instantie:

`aws lightsail delete-instance --instance-name {{naam}}`
