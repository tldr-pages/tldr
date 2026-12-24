# aws s3

> CLI voor AWS S3 - biedt opslag via webserviceinterfaces.
> Sommige subcommando's, zoals `cp`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/>.

- Toon bestanden in een bucket:

`aws s3 ls {{bucket_naam}}`

- Synchroniseer bestanden in een map van lokaal naar bucket:

`aws s3 sync {{pad/naar/map}} s3://{{bucket_naam}}`

- Synchroniseer bestanden en mappen van bucket naar lokaal:

`aws s3 sync s3://{{bucket_naam}} {{pad/naar/doel}}`

- Synchroniseer bestanden in een map met uitsluitingen:

`aws s3 sync {{pad/naar/map}} s3://{{bucket_naam}} --exclude {{pad/naar/bestand}} --exclude {{pad/naar/map}}/*`

- Verwijder een bestand uit een bucket:

`aws s3 rm s3://{{bucket}}/{{pad/naar/bestand}}`

- Simuleer een commando zonder wijzigingen aan te brengen:

`aws s3 {{elk_commando}} --dryrun`
