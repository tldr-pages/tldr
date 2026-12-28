# aws s3 sync

> Synchroniseer recursief bestanden en mappen tussen je lokale systeem en een S3-bucket, of tussen S3-buckets.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/sync.html>.

- Synchroniseer bestanden in een map van lokaal naar een bucket:

`aws s3 sync {{pad/naar/map}} s3://{{bucket_naam}}/{{pad/naar/externe_locatie}}`

- Synchroniseer bestanden in een map van een bucket naar lokaal:

`aws s3 sync s3://{{bucket_naam}}/{{pad/naar/externe_locatie}} {{pad/naar/map}}`

- Synchroniseer objecten tussen twee buckets:

`aws s3 sync s3://{{bucket_bron_naam}}/{{pad/naar/externe_locatie}} s3://{{bucket_doel_naam}}/{{pad/naar/externe_locatie}}`

- Synchroniseer lokale bestanden naar S3 en sluit specifieke bestanden of mappen uit:

`aws s3 sync {{pad/naar/map}} s3://{{bucket_naam}}/{{pad/naar/externe_locatie}} --exclude {{pad/naar/bestand}} --exclude {{pad/naar/map}}/*`

- Synchroniseer objecten tussen buckets en verwijder bestanden in de bestemming die niet in de bron staan:

`aws s3 sync s3://{{bucket_bron_naam}}/{{pad/naar/externe_locatie}} s3://{{bucket_doel_naam}}/{{pad/naar/externe_locatie}} --delete`

- Synchroniseer naar S3 met geavanceerde opties (stel ACL en opslagklasse in):

`aws s3 sync {{pad/naar/lokale_map}} s3://{{bucket_naam}}/{{pad/naar/externe_locatie}} --acl {{private|public-read}} --storage-class {{STANDARD_IA|GLACIER}}`

- Synchroniseer bestanden naar S3 en sla ongewijzigde bestanden over (vergelijk grootte en wijzigingstijd):

`aws s3 sync {{pad/naar/map}} s3://{{bucket_naam}}/{{pad/naar/externe_locatie}} --size-only`

- Toon de help:

`aws s3 sync help`
