# aws s3 presign

> Genereer vooraf ondertekende URL's voor Amazon S3-objecten.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html>.

- Genereer een vooraf ondertekende URL voor een specifiek S3-object die één uur geldig is:

`aws s3 presign s3://{{bucket_naam}}/{{pad/naar/bestand}}`

- Genereer een vooraf ondertekende URL met een specifieke geldigheidsduur:

`aws s3 presign s3://{{bucket_naam}}/{{pad/naar/bestand}} --expires-in {{duur_in_seconden}}`

- Toon de help:

`aws s3 presign help`
