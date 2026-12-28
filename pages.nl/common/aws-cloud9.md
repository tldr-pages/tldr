# aws cloud9

> Beheer Cloud9 - een verzameling tools om software in de cloud te schrijven, bouwen, uitvoeren, testen, debuggen en uit te brengen.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/cloud9/>.

- Toon de identifiers van alle Cloud9-ontwikkelomgevingen:

`aws cloud9 list-environments`

- Maak een Cloud9-ontwikkelomgeving aan:

`aws cloud9 create-environment-ec2 --name {{naam}} --instance-type {{instance_type}}`

- Toon informatie over Cloud9-ontwikkelomgevingen:

`aws cloud9 describe-environments --environment-ids {{omgeving_ids}}`

- Voeg een omgevingslid toe aan een Cloud9-ontwikkelomgeving:

`aws cloud9 create-environment-membership --environment-id {{omgeving_id}} --user-arn {{gebruiker_arn}} --permissions {{machtigingen}}`

- Toon statusinformatie van een Cloud9-ontwikkelomgeving:

`aws cloud9 describe-environment-status --environment-id {{omgeving_id}}`

- Verwijder een Cloud9-omgeving:

`aws cloud9 delete-environment --environment-id {{omgeving_id}}`

- Verwijder een omgevingslid uit een ontwikkelomgeving:

`aws cloud9 delete-environment-membership --environment-id {{omgeving_id}} --user-arn {{gebruiker_arn}}`
