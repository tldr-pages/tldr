# aws cloudformation

> Modelleer, provisioneer en beheer AWS- en externe resources door infrastructuur als code te behandelen.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/cloudformation/>.

- Maak een stack aan vanuit een sjabloonbestand:

`aws cloudformation create-stack --stack-name {{stack_naam}} --region {{regio}} --template-body {{file://pad/naar/bestand.yml}} --profile {{profiel}}`

- Verwijder een stack:

`aws cloudformation delete-stack --stack-name {{stack_naam}} --profile {{profiel}}`

- Toon alle stacks:

`aws cloudformation list-stacks --profile {{profiel}}`

- Toon alle actieve stacks:

`aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE --profile {{profiel}}`

- Controleer de status van een stack:

`aws cloudformation describe-stacks --stack-name {{stack_id}} --profile {{profiel}}`

- Start driftdetectie voor een stack:

`aws cloudformation detect-stack-drift --stack-name {{stack_id}} --profile {{profiel}}`

- Controleer de driftstatus van een stack met de `StackDriftDetectionId` uit de uitvoer van het vorige commando:

`aws cloudformation describe-stack-resource-drifts --stack-name {{stack_drift_detectie_id}} --profile {{profiel}}`
