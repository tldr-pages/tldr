# dolt commit

> Commit gestagede wijzigingen aan tabellen.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-commit>.

- Commit alle gestagede wijzigingen en open de door `$EDITOR` opgegeven editor om het commitbericht in te voeren:

`dolt commit`

- Commit alle gestagede wijzigingen met het opgegeven bericht:

`dolt commit {{[-m|--message]}} "{{commitbericht}}"`

- Stage alle niet-gestagede wijzigingen aan tabellen voordat er wordt gecommit:

`dolt commit {{[-a|--all]}}`

- Gebruik de opgegeven ISO 8601-commitdatum (standaard de huidige datum en tijd):

`dolt commit --date "{{2021-12-31T00:00:00}}"`

- Gebruik de opgegeven auteur voor de commit:

`dolt commit --author "{{auteursnaam}} <{{auteur_e-mail}}>"`

- Sta het aanmaken van een lege commit zonder wijzigingen toe:

`dolt commit --allow-empty`

- Negeer waarschuwingen over foreign keys:

`dolt commit {{[-f|--force]}}`
