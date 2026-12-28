# aws iam

> Werk met Identity and Access Management (IAM), een webservice voor het veilig beheren van toegang tot AWS-services.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/iam/>.

- Toon gebruikers:

`aws iam list-users`

- Toon beleidsregels:

`aws iam list-policies`

- Toon groepen:

`aws iam list-groups`

- Toon gebruikers in een groep:

`aws iam get-group --group-name {{groep_naam}}`

- Beschrijf een IAM-beleid:

`aws iam get-policy --policy-arn arn:aws:iam::aws:policy/{{beleid_naam}}`

- Toon toegangssleutels:

`aws iam list-access-keys`

- Toon toegangssleutels van een specifieke gebruiker:

`aws iam list-access-keys --user-name {{gebruikersnaam}}`

- Toon de help:

`aws iam help`
