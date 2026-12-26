# aws logs

> Werk met logbestanden van diverse AWS-services.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/logs/>.

- Toon loggroepen:

`aws logs list-log-groups`

- Poll continu de logs van een CloudWatch-loggroep:

`aws logs tail {{loggroep_naam}} --follow`

- Volg de logs van een CloudWatch-loggroep op basis van een filter:

`aws logs tail {{loggroep_naam}} --filter-pattern {{patroon}}`

- Stream bijna realtime logs van een loggroep:

`aws logs start-live-tail --log-group-identifiers {{loggroep_naam}}`

- Exporteer logs naar een S3-bucket:

`aws logs create-export-task --log-group-name {{loggroep_naam}} --from {{start_tijd}} --to {{eind_tijd}} --destination {{s3_bucket_naam}}`
