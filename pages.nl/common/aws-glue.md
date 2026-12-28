# aws glue

> CLI voor AWS Glue.
> Definieer het publieke endpoint voor de AWS Glue-service.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/glue/>.

- Toon taken:

`aws glue list-jobs`

- Start een taak:

`aws glue start-job-run --job-name {{taak_naam}}`

- Start het uitvoeren van een workflow:

`aws glue start-workflow-run --name {{workflow_naam}}`

- Toon triggers:

`aws glue list-triggers`

- Start een trigger:

`aws glue start-trigger --name {{trigger_naam}}`

- Maak een dev-endpoint aan:

`aws glue create-dev-endpoint --endpoint-name {{naam}} --role-arn {{rol_arn_van_endpoint}}`
