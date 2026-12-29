# aws

> De officiële CLI-tool voor Amazon Web Services.
> Sommige subcommando's, zoals `s3`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/>.

- Configureer de AWS Command-line:

`aws configure wizard`

- Configureer de AWS Command-line met SSO:

`aws configure sso`

- Toon de identiteit van de aanroeper (gebruikt om problemen met machtigingen op te sporen):

`aws sts get-caller-identity`

- Toon AWS-resources in een regio en geef de uitvoer in YAML:

`aws dynamodb list-tables --region {{us-east-1}} --output yaml`

- Gebruik auto prompt als hulp bij een commando:

`aws iam create-user --cli-auto-prompt`

- Open een interactieve wizard voor een AWS-resource:

`aws dynamodb wizard {{nieuwe_tabel}}`

- Genereer een JSON CLI-skelet (handig voor infrastructure as code):

`aws dynamodb update-table --generate-cli-skeleton`

- Toon de help voor een specifiek commando:

`aws {{commando}} help`
