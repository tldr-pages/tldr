# rails routes

> Toon routes in een Rails-applicatie.
> Meer informatie: <https://guides.rubyonrails.org/routing.html>.

- Toon alle routes:

`rails routes`

- Toon alle routes in een uitgebreid formaat:

`rails routes {{[-E|--expanded]}}`

- Toon routes die gedeeltelijk overeenkomen met de naam van een URL-helpermethode, HTTP-werkwoord of URL-pad:

`rails routes {{[-g|--grep]}} {{posts_path|GET|/posts}}`

- Toon routes die naar een opgegeven controller verwijzen:

`rails routes {{[-c|--controller]}} {{posts|Posts|Blogs::PostsController}}`
