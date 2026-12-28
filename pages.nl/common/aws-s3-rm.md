# aws s3 rm

> Verwijder S3-objecten.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/rm.html>.

- Verwijder een specifiek S3-object:

`aws s3 rm s3://{{bucket_naam}}/{{pad/naar/bestand}}`

- Simuleer het verwijderen van een specifiek S3-object zonder het daadwerkelijk te verwijderen:

`aws s3 rm s3://{{bucket_naam}}/{{pad/naar/bestand}} --dryrun`

- Verwijder een object van een specifiek S3-toegangspunt:

`aws s3 rm s3://arn:aws:s3:{{regio}}:{{account_id}}:{{access_point}}/{{access_point_naam}}/{{object_sleutel}}`

- Verwijder alle objecten uit een bucket (maak de bucket leeg):

`aws s3 rm s3://{{bucket_naam}} --recursive`

- Toon de help:

`aws s3 rm help`
