# aws dynamodb

> Beheer een AWS DynamoDB-database, een snelle NoSQL-database met voorspelbare prestaties en naadloze schaalbaarheid.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/dynamodb/>.

- Maak een tabel aan:

`aws dynamodb create-table --table-name {{tabel_naam}} --attribute-definitions {{AttributeName=S,AttributeType=S}} --key-schema {{AttributeName=S,KeyType=HASH}} --provisioned-throughput {{ReadCapacityUnits=5,WriteCapacityUnits=5}}`

- Toon alle tabellen in DynamoDB:

`aws dynamodb list-tables`

- Toon details over een specifieke tabel:

`aws dynamodb describe-table --table-name {{tabel_naam}}`

- Voeg een item toe aan een tabel:

`aws dynamodb put-item --table-name {{tabel_naam}} --item '{{{"AttributeName": {"S": "value"\}\}}}'`

- Haal een item op uit een tabel:

`aws dynamodb get-item --table-name {{tabel_naam}} --key '{{{"ID": {"N": "1"\}\}}}'`

- Werk een item in de tabel bij:

`aws dynamodb update-item --table-name {{tabel_naam}} --key '{{{"ID": {"N": "1"\}\}}}' --update-expression "{{SET Name = :n}}" --expression-attribute-values '{{{":n": {"S": "Jane"\}\}}}'`

- Scan items in de tabel:

`aws dynamodb scan --table-name {{tabel_naam}}`

- Verwijder een item uit de tabel:

`aws dynamodb delete-item --table-name {{tabel_naam}} --key '{{{"ID": {"N": "1"\}\}}}'`
