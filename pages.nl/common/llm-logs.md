# llm logs

> Bekijk prompts en antwoorden die door het commando `llm` in een SQLite-database zijn gelogd.
> Meer informatie: <https://llm.datasette.io/en/stable/help.html#llm-logs-help>.

- Toon de meest recent gelogde prompts en hun antwoorden (standaard 3):

`llm logs list`

- Toon de [n] meest recente items:

`llm logs list {{[-n|--count]}} {{10}}`

- Doorzoek gelogde prompts en antwoorden op een zoekopdracht ([q]uery):

`llm logs list {{[-q|--query]}} {{zoekopdracht}}`

- Toon de huidige status van het loggen naar de database:

`llm logs status`

- Schakel het loggen van alle prompts uit:

`llm logs off`

- Schakel het loggen weer in:

`llm logs on`

- Toon het pad naar het databasebestand `logs.db`:

`llm logs path`

- Maak een back-up van de logdatabase in een bestand:

`llm logs backup {{pad/naar/back-up.db}}`
