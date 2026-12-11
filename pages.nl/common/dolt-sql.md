# dolt sql

> Voer een SQL-query uit. Meerdere SQL-statements moeten door puntkomma's worden gescheiden.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-sql>.

- Voer een enkele query uit:

`dolt sql {{[-q|--query]}} "{{INSERT INTO t values (1, 3);}}"`

- Toon alle opgeslagen queries:

`dolt sql {{[-l|--list-saved]}}`
