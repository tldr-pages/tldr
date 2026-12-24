# npm org

> Beheer organisaties.
> Meer informatie: <https://docs.npmjs.com/cli/npm-org/>.

- Voeg een nieuwe gebruiker toe aan een organisatie:

`npm org set {{organisatienaam}} {{gebruikersnaam}}`

- Wijzig de rol van een gebruiker in een organisatie:

`npm org set {{organisatienaam}} {{gebruikersnaam}} {{developer|admin|owner}}`

- Verwijder een gebruiker uit een organisatie:

`npm org rm {{organisatienaam}} {{gebruikersnaam}}`

- Toon alle gebruikers in een organisatie:

`npm org ls {{organisatienaam}}`

- Toon alle gebruikers in een organisatie, uitvoer in JSON-formaat:

`npm org ls {{organisatienaam}} --json`

- Toon de rol van een gebruiker in een organisatie:

`npm org ls {{organisatienaam}} {{gebruikersnaam}}`
