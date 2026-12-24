# aws batch

> Voer batchverwerkingstaken uit via de AWS Batch-service.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/batch/>.

- Toon actieve batchtaken:

`aws batch list-jobs --job-queue {{wachtrij_naam}}`

- Maak een compute-omgeving aan:

`aws batch create-compute-environment --compute-environment-name {{compute_omgeving_naam}} --type {{type}}`

- Maak een wachtrij voor batchtaken aan:

`aws batch create-job-queue --job-queue-name {{wachtrij_naam}} --priority {{prioriteit}} --compute-environment-order {{compute_omgeving}}`

- Dien een taak in:

`aws batch submit-job --job-name {{taak_naam}} --job-queue {{taakwachtrij}} --job-definition {{taakdefinitie}}`

- Beschrijf de lijst met batchtaken:

`aws batch describe-jobs --jobs {{taken}}`

- Annuleer een taak:

`aws batch cancel-job --job-id {{taak_id}} --reason {{reden}}`
