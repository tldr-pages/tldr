# aws s3 cp

> Kopieer lokale bestanden of S3-objecten naar een andere locatie, lokaal of in S3.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html>.

- Kopieer een bestand van lokaal naar een specifieke bucket:

`aws s3 cp {{pad/naar/bestand}} s3://{{bucket_naam}}/{{pad/naar/extern_bestand}}`

- Kopieer een specifiek S3-object naar een andere bucket:

`aws s3 cp s3://{{bucket_naam1}}/{{pad/naar/bestand}} s3://{{bucket_naam2}}/{{pad/naar/doel}}`

- Kopieer een specifiek S3-object naar een andere bucket met behoud van de oorspronkelijke naam:

`aws s3 cp s3://{{bucket_naam1}}/{{pad/naar/bestand}} s3://{{bucket_naam2}}`

- Kopieer S3-objecten recursief naar een lokale map:

`aws s3 cp s3://{{bucket_naam}} . --recursive`

- Toon de help:

`aws s3 cp help`
