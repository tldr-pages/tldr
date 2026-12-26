# rails

> Een server-side MVC-framework geschreven in Ruby.
> Sommige subopdrachten zoals `generate` hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://guides.rubyonrails.org/command_line.html>.

- Maak een nieuw Rails-project aan:

`rails new "{{project_naam}}"`

- Genereer een scaffold voor een model met de naam Post, met vooraf gedefinieerde attributen title en body:

`rails generate scaffold Post title:string body:text`

- Voer migraties uit:

`rails db:migrate`

- Toon alle routes:

`rails routes`

- Start een lokale server voor het huidige project op poort 3000:

`rails server`

- Start een lokale server voor het huidige project op een opgegeven poort:

`rails server {{[-p|--port]}} "{{poort}}"`

- Open een console om vanaf de opdrachtregel met de applicatie te communiceren:

`rails console`

- Toon de versie:

`rails {{[-v|--version]}}`
