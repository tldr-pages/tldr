# aws s3 website

> Stel de websiteconfiguratie van een bucket in.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/s3/website.html>.

- Configureer een bucket als statische website:

`aws s3 website {{s3://bucket-naam}} --index-document {{index.html}}`

- Configureer een foutpagina voor de website:

`aws s3 website {{s3://bucket-naam}} --index-document {{index.html}} --error-document {{error.html}}`
