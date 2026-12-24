# rails generate

> Genereer nieuwe Rails-sjablonen in een bestaand project.
> Meer informatie: <https://guides.rubyonrails.org/command_line.html#bin-rails-generate>.

- Toon alle beschikbare generators:

`rails generate`

- Genereer een nieuw model met de naam Post met de attributen title en body:

`rails generate model {{Post}} {{title:string}} {{body:text}}`

- Genereer een nieuwe controller met de naam Posts met de acties index, show, new en create:

`rails generate controller {{Posts}} {{index}} {{show}} {{new}} {{create}}`

- Genereer een nieuwe migratie die een category-attribuut toevoegt aan een bestaand model met de naam Post:

`rails generate migration {{AddCategoryToPost}} {{category:string}}`

- Genereer een scaffold voor een model met de naam Post, met vooraf gedefinieerde attributen title en body:

`rails generate scaffold {{Post}} {{title:string}} {{body:text}}`
