# cradle install

> Installeer de componenten van het Cradle PHP-framework.
> Meer informatie: <https://cradlephp.github.io/docs/3.B.-Reference-Command-Line-Tools.html#install>.

- Installeer de componenten van Cradle (de gebruiker wordt om verdere details gevraagd):

`cradle install`

- Overschrijf bestanden geforceerd:

`cradle install {{[-f|--force]}}`

- Sla het uitvoeren van SQL-migraties over:

`cradle install --skip-sql`

- Sla het uitvoeren van pakketupdates over:

`cradle install --skip-versioning`

- Gebruik specifieke databasegegevens:

`cradle install -h {{hostnaam}} -u {{gebruikersnaam}} -p {{wachtwoord}}`
