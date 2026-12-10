# cradle sql

> Beheer Cradle SQL-databases.
> Meer informatie: <https://cradlephp.github.io/docs/3.B.-Reference-Command-Line-Tools.html#sql>.

- Bouw het databaseschema opnieuw op:

`cradle sql build`

- Bouw het databaseschema van een specifiek pakket opnieuw op:

`cradle sql build {{pakket}}`

- Leeg de volledige database:

`cradle sql flush`

- Leeg de databasetabellen van een specifiek pakket:

`cradle sql flush {{pakket}}`

- Vul de tabellen voor alle pakketten:

`cradle sql populate`

- Vul de tabellen voor een specifiek pakket:

`cradle sql populate {{pakket}}`
