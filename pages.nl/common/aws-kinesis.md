# aws kinesis

> Werk met Amazon Kinesis Data Streams, een service die elastisch schaalt voor realtimeverwerking van grote streaminggegevens.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/kinesis/index.html#cli-aws-kinesis>.

- Toon alle streams in het account:

`aws kinesis list-streams`

- Schrijf één record naar een Kinesis-stream:

`aws kinesis put-record --stream-name {{naam}} --partition-key {{sleutel}} --data {{base64_encoded_bericht}}`

- Schrijf een record naar een Kinesis-stream met inline Base64-codering:

`aws kinesis put-record --stream-name {{naam}} --partition-key {{sleutel}} --data "$( echo "{{mijn onbewerkte bericht}}" | base64 )"`

- Toon de beschikbare shards van een stream:

`aws kinesis list-shards --stream-name {{naam}}`

- Haal een shard-iterator op om te lezen vanaf het oudste bericht in de shard van een stream:

`aws kinesis get-shard-iterator --shard-iterator-type TRIM_HORIZON --stream-name {{naam}} --shard-id {{shard_id}}`

- Lees records uit een shard met behulp van een shard-iterator:

`aws kinesis get-records --shard-iterator {{iterator}}`
