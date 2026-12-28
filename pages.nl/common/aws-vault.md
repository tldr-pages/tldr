# aws-vault

> Een kluis voor het veilig opslaan van en toegang krijgen tot AWS-inloggegevens in ontwikkelomgevingen.
> Meer informatie: <https://github.com/99designs/aws-vault>.

- Voeg inloggegevens toe aan de beveiligde keystore:

`aws-vault add {{profiel}}`

- Voer een commando uit met AWS-inloggegevens in de omgeving:

`aws-vault exec {{profiel}} -- {{aws s3 ls}}`

- Open een browservenster en log in op de AWS Console:

`aws-vault login {{profiel}}`

- Toon profielen, samen met hun inloggegevens en sessies:

`aws-vault list`

- Roteer AWS-inloggegevens:

`aws-vault rotate {{profiel}}`

- Verwijder inloggegevens uit de beveiligde keystore:

`aws-vault remove {{profiel}}`
