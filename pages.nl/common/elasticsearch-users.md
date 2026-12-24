# elasticsearch-users

> Beheer gebruikers van de native realm in Elasticsearch, inclusief het aanmaken, bijwerken en verwijderen van gebruikers.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/users-command>.

- Voeg interactief een nieuwe gebruiker toe (vraagt om een wachtwoord):

`elasticsearch-users useradd {{gebruikersnaam}}`

- Voeg een nieuwe gebruiker toe en geef rollen op:

`elasticsearch-users useradd {{gebruikersnaam}} -r {{rol1,rol2}}`

- Wijzig het wachtwoord van een bestaande gebruiker:

`elasticsearch-users passwd {{gebruikersnaam}}`

- Verwijder een gebruiker:

`elasticsearch-users userdel {{gebruikersnaam}}`

- Toon alle gebruikers in de native realm:

`elasticsearch-users list`
