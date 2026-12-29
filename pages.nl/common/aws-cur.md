# aws cur

> Maak, bevraag en verwijder AWS-gebruiksrapportdefinities.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/cur/>.

- Maak een AWS-definitie voor een kosten- en gebruiksrapport aan vanuit een JSON-bestand:

`aws cur put-report-definition --report-definition file://{{pad/naar/rapportdefinitie.json}}`

- Toon de gebruiksrapportdefinities van het ingelogde account:

`aws cur describe-report-definitions`

- Verwijder een gebruiksrapportdefinitie:

`aws cur --region {{aws_regio}} delete-report-definition --report-name {{rapport}}`
