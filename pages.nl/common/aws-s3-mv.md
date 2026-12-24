# aws s3 mv

> Verplaats lokale bestanden of S3-objecten naar een andere locatie, lokaal of in S3.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/mv.html>.

- Verplaats een bestand van lokaal naar een opgegeven bucket:

`aws s3 mv {{pad/naar/lokaal_bestand}} s3://{{bucket_naam}}/{{pad/naar/extern_bestand}}`

- Verplaats een specifiek S3-object naar een andere bucket:

`aws s3 mv s3://{{bucket_naam1}}/{{pad/naar/bestand}} s3://{{bucket_naam2}}/{{pad/naar/doel}}`

- Verplaats een specifiek S3-object naar een andere bucket met behoud van de oorspronkelijke naam:

`aws s3 mv s3://{{bucket_naam1}}/{{pad/naar/bestand}} s3://{{bucket_naam2}}`

- Toon de help:

`aws s3 mv help`
