# aws workmail

> Beheer Amazon WorkMail.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/workmail/>.

- Toon alle WorkMail-organisaties:

`aws workmail list-organizations`

- Toon alle gebruikers van een specifieke organisatie:

`aws workmail list-users --organization-id {{organization_id}}`

- Maak een WorkMail-gebruiker aan in een specifieke organisatie:

`aws workmail create-user --name {{gebruikersnaam}} --display-name {{naam}} --password {{wachtwoord}} --organization-id {{organization_id}}`

- Registreer en activeer een groep/gebruiker in WorkMail:

`aws workmail register-to-work-mail --entity-id {{entity_id}} --email {{e-mail}} --organization-id {{organization_id}}`

- Maak een WorkMail-groep aan in een specifieke organisatie:

`aws workmail create-group --name {{groep_naam}} --organization-id {{organization_id}}`

- Koppel een lid aan een specifieke groep:

`aws workmail associate-member-to-group --group-id {{groep_id}} --member-id {{lid_id}} --organization-id {{organization_id}}`

- Deregistreer en deactiveer een gebruiker/groep uit WorkMail:

`aws workmail deregister-from-work-mail --entity-id {{entity_id}} --organization-id {{organization_id}}`

- Verwijder een gebruiker uit een organisatie:

`aws workmail delete-user --user-id {{gebruiker_id}} --organization-id {{organization_id}}`
