# npm access

> Stel het toegangsniveau van gepubliceerde pakketten in.
> Meer informatie: <https://docs.npmjs.com/cli/npm-access/>.

- Toon pakketten van een gebruiker of scope:

`npm access list packages {{gebruiker|scope|scope:team}} {{pakketnaam}}`

- Toon medewerkers aan een pakket:

`npm access list collaborators {{pakketnaam}} {{gebruikersnaam}}`

- Haal de status van een pakket op:

`npm access get status {{pakketnaam}}`

- Stel de status van een pakket in (openbaar of privé):

`npm access set status={{public|private}} {{pakketnaam}}`

- Verleen toegang tot een pakket:

`npm access grant {{read-only|read-write}} {{scope:team}} {{pakketnaam}}`

- Trek de toegang tot een pakket in:

`npm access revoke {{scope:team}} {{pakketnaam}}`

- Configureer de vereiste voor tweestapsverificatie:

`npm access set mfa={{none|publish|automation}} {{pakketnaam}}`
