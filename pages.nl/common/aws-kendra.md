# aws kendra

> CLI voor AWS Kendra.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/kendra/>.

- Maak een index aan:

`aws kendra create-index --name {{naam}} --role-arn {{rol_arn}}`

- Toon indexen:

`aws kendra list-indexes`

- Beschrijf een index:

`aws kendra describe-index --id {{index_id}}`

- Toon databronnen:

`aws kendra list-data-sources`

- Beschrijf een databron:

`aws kendra describe-data-source --id {{databron_id}}`

- Toon zoeksuggesties:

`aws kendra get-query-suggestions --index-id {{index_id}} --query-text {{query_tekst}}`
