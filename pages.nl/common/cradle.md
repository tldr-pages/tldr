# cradle

> Het Cradle PHP-framework.
> Sommige subcommando's zoals `install`, `package`, enz. hebben hun eigen documentatie.
> Meer informatie: <https://cradlephp.github.io/docs/3.B.-Reference-Command-Line-Tools.html>.

- Installeer Cradle-componenten (vraagt om aanvullende informatie):

`cradle install`

- Forceer de installatie en overschrijf bestanden:

`cradle install {{[-f|--force]}}`

- Maak verbinding met een externe server (zie `config/deploy.php`):

`cradle connect {{servernaam}}`

- Toon de huidige Cradle-configuratie:

`cradle config show`

- Installeer een pakket in de huidige Cradle-instantie:

`cradle package install {{pakketnaam}}`

- Toon geïnstalleerde pakketten:

`cradle package list`

- Toon de help:

`cradle help`

- Toon de versie:

`cradle --version`
