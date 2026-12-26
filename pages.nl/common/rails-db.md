# rails db

> Verschillende database-gerelateerde subopdrachten voor Ruby on Rails.
> Meer informatie: <https://guides.rubyonrails.org/active_record_migrations.html>.

- Maak databases aan, laad het schema en initialiseer met seed-data:

`rails db:setup`

- Open de databaseconsole:

`rails db`

- Maak de databases aan die in de huidige omgeving zijn gedefinieerd:

`rails db:create`

- Verwijder de databases die in de huidige omgeving zijn gedefinieerd:

`rails db:drop`

- Voer openstaande migraties uit:

`rails db:migrate`

- Toon de status van elk migratiebestand:

`rails db:migrate:status`

- Maak de laatste migratie ongedaan:

`rails db:rollback`

- Vul de huidige database met data die in `db/seeds.rb` is gedefinieerd:

`rails db:seed`
