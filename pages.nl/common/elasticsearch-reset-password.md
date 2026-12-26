# elasticsearch-reset-password

> Reset de wachtwoorden van gebruikers in de native realm en van ingebouwde gebruikers.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/reset-password>.

- Reset het wachtwoord van de gebruiker naar een automatisch gegenereerde waarde en print deze in de console:

`elasticsearch-reset-password {{[-u|--username]}} {{gebruiker}}`

- Vraag interactief om het wachtwoord van een native gebruiker te resetten:

`elasticsearch-reset-password {{[-u|--username]}} {{gebruiker}} {{[-i|--interactive]}}`

- Reset interactief het wachtwoord van een gebruiker via de URL van een opgegeven Elasticsearch-node:

`elasticsearch-reset-password --url {{host}}:{{poort}} {{[-u|--username]}} {{gebruiker}} {{[-i|--interactive]}}`
