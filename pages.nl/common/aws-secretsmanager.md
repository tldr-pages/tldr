# aws secretsmanager

> Sla secrets op, beheer en haal ze op.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/>.

- Toon secrets die door de secrets manager in het huidige account zijn opgeslagen:

`aws secretsmanager list-secrets`

- Toon alle secrets, maar toon alleen de namen en ARN's van de secrets (overzichtelijk):

`aws secretsmanager list-secrets --query 'SecretList[*].{Name: Name, ARN: ARN}'`

- Maak een secret aan:

`aws secretsmanager create-secret --name {{naam}} --description "{{secret_beschrijving}}" --secret-string '{{secret}}'`

- Verwijder een secret (voeg `--force-delete-without-recovery` toe om direct te verwijderen zonder herstelperiode):

`aws secretsmanager delete-secret --secret-id {{name|arn}}`

- Toon details van een secret, behalve de geheime tekst:

`aws secretsmanager describe-secret --secret-id {{name|arn}}`

- Haal de waarde van een secret op (laat `--version-stage` weg om de nieuwste versie van het secret op te halen):

`aws secretsmanager get-secret-value --secret-id {{name|arn}} --version-stage {{secret_versie}}`

- Roteer het secret onmiddellijk met een Lambda-functie:

`aws secretsmanager rotate-secret --secret-id {{name|arn}} --rotation-lambda-arn {{arn_van_lambda_functie}}`

- Roteer het secret automatisch elke 30 dagen met een Lambda-functie:

`aws secretsmanager rotate-secret --secret-id {{name|arn}} --rotation-lambda-arn {{arn_van_lambda_functie}} --rotation-rules AutomaticallyAfterDays=30`
