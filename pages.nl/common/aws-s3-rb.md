# aws s3 rb

> Verwijder een lege S3-bucket.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/rb.html>.

- Verwijder een lege S3-bucket:

`aws s3 rb s3://{{bucket_naam}}`

- Forceer het verwijderen van een S3-bucket en de objecten zonder versies (mislukt als er objecten met versies aanwezig zijn):

`aws s3 rb s3://{{bucket_naam}} --force`
