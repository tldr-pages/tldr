# aws sqs

> Maak en verwijder wachtrijen en verstuur berichten ernaartoe voor de AWS SQS-service.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/sqs/>.

- Toon alle beschikbare wachtrijen:

`aws sqs list-queues`

- Toon de URL van een specifieke wachtrij:

`aws sqs get-queue-url --queue-name {{wachtrij_naam}}`

- Maak een wachtrij aan met specifieke attributen uit een bestand in JSON-formaat:

`aws sqs create-queue --queue-name {{wachtrij_naam}} --attributes {{file://pad/naar/attributen_bestand.json}}`

- Verstuur een specifiek bericht naar een wachtrij:

`aws sqs send-message --queue-url https://sqs.{{regio}}.amazonaws.com/{{wachtrij_naam}} --message-body "{{bericht_inhoud}}" --delay-seconds {{vertraging}} --message-attributes {{file://pad/naar/attributen_bestand.json}}`

- Verwijder het opgegeven bericht uit een wachtrij:

`aws sqs delete-message --queue-url {{https://queue_url}} --receipt-handle {{receipt_handle}}`

- Verwijder een specifieke wachtrij:

`aws sqs delete-queue --queue-url https://sqs.{{regio}}.amazonaws.com/{{wachtrij_naam}}`

- Verwijder alle berichten uit de opgegeven wachtrij:

`aws sqs purge-queue --queue-url https://sqs.{{regio}}.amazonaws.com/{{wachtrij_naam}}`

- Sta een specifiek AWS-account toe om berichten naar de wachtrij te sturen:

`aws sqs add-permission --queue-url https://sqs.{{regio}}.amazonaws.com/{{wachtrij_naam}} --label {{machtiging_naam}} --aws-account-ids {{account_id}} --actions SendMessage`
