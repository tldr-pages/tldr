# aws s3 ls

> Toon AWS S3-buckets, mappen (prefixes) en bestanden (objecten).
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/ls.html>.

- Toon alle buckets:

`aws s3 ls`

- Toon bestanden en mappen in de root van een bucket (`s3://` is optioneel):

`aws s3 ls s3://{{bucket_naam}}`

- Toon bestanden en mappen direct in een map:

`aws s3 ls {{bucket_naam}}/{{pad/naar/map}}/`

- Toon alle bestanden in een bucket:

`aws s3 ls --recursive {{bucket_naam}}`

- Toon alle bestanden in een pad met een bepaald voorvoegsel:

`aws s3 ls --recursive {{bucket_naam}}/{{pad/naar/map}}/{{voorvoegsel}}`

- Toon de help:

`aws s3 ls help`
