# aws lambda

> Gebruik AWS Lambda, een computeservice om code uit te voeren zonder servers te provisioneren of te beheren.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/lambda/>.

- Voer een functie uit:

`aws lambda invoke --function-name {{naam}} {{pad/naar/antwoord.json}}`

- Voer een functie uit met een invoerpayload in JSON-formaat:

`aws lambda invoke --function-name {{naam}} --payload {{json}} {{pad/naar/antwoord.json}}`

- Toon functies:

`aws lambda list-functions`

- Toon de configuratie van een functie:

`aws lambda get-function-configuration --function-name {{naam}}`

- Toon aliassen van een functie:

`aws lambda list-aliases --function-name {{naam}}`

- Toon de configuratie van gereserveerde gelijktijdigheid voor een functie:

`aws lambda get-function-concurrency --function-name {{naam}}`

- Toon welke AWS-services de functie mogen aanroepen:

`aws lambda get-policy --function-name {{naam}}`
