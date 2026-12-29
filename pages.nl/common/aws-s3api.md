# aws s3api

> Maak en verwijder Amazon S3-buckets en bewerk bucketeigenschappen.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3api/>.

- Maak een bucket aan in een specifieke regio:

`aws s3api create-bucket --bucket {{bucket_naam}} --region {{regio}} --create-bucket-configuration LocationConstraint={{regio}}`

- Verwijder een bucket:

`aws s3api delete-bucket --bucket {{bucket_naam}}`

- Toon buckets:

`aws s3api list-buckets`

- Toon de objecten in een bucket en toon alleen de sleutel en grootte van elk object:

`aws s3api list-objects --bucket {{bucket_naam}} --query '{{Contents[].{Key: Key, Size: Size}}}'`

- Voeg een object toe aan een bucket:

`aws s3api put-object --bucket {{bucket_naam}} --key {{object_sleutel}} --body {{pad/naar/bestand}}`

- Download een object uit een bucket (het uitvoerbestand is altijd het laatste argument):

`aws s3api get-object --bucket {{bucket_naam}} --key {{object_sleutel}} {{pad/naar/uitvoerbestand}}`

- Pas een Amazon S3-bucketbeleid toe op een opgegeven bucket:

`aws s3api put-bucket-policy --bucket {{bucket_naam}} --policy file://{{pad/naar/bucketbeleid.json}}`

- Download het Amazon S3-bucketbeleid van een opgegeven bucket:

`aws s3api get-bucket-policy --bucket {{bucket_naam}} --query Policy --output {{json|table|text|yaml|yaml-stream}} >{{pad/naar/bucketbeleid}}`
