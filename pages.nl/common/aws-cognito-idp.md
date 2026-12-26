# aws cognito-idp

> Configureer een Amazon Cognito-gebruikerspool en de bijbehorende gebruikers en groepen en authenticeer ze.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/>.

- Maak een nieuwe Cognito-gebruikerspool aan:

`aws cognito-idp create-user-pool --pool-name {{naam}}`

- Toon alle gebruikerspools:

`aws cognito-idp list-user-pools --max-results {{10}}`

- Verwijder een specifieke gebruikerspool:

`aws cognito-idp delete-user-pool --user-pool-id {{gebruikerspool_id}}`

- Maak een gebruiker aan in een specifieke pool:

`aws cognito-idp admin-create-user --username {{gebruikersnaam}} --user-pool-id {{gebruikerspool_id}}`

- Toon de gebruikers van een specifieke pool:

`aws cognito-idp list-users --user-pool-id {{gebruikerspool_id}}`

- Verwijder een gebruiker uit een specifieke pool:

`aws cognito-idp admin-delete-user --username {{gebruikersnaam}} --user-pool-id {{gebruikerspool_id}}`
