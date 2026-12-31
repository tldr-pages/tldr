# aws sts

> Met Security Token Service (STS) kunnen IAM-gebruikers of gefedereerde gebruikers tijdelijke inloggegevens aanvragen.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/sts/>.

- Verkrijg tijdelijke beveiligingsinloggegevens voor toegang tot specifieke AWS-resources:

`aws sts assume-role --role-arn {{aws_rol_arn}}`

- Toon de IAM-gebruiker of rol waarvan de inloggegevens worden gebruikt om de bewerking aan te roepen:

`aws sts get-caller-identity`
