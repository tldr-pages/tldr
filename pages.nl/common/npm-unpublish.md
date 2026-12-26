# npm unpublish

> Verwijder een pakket uit de npm-registry.
> Meer informatie: <https://docs.npmjs.com/cli/npm-unpublish/>.

- Trek een specifieke pakketversie in:

`npm unpublish {{pakketnaam}}@{{versie}}`

- Trek het hele pakket in:

`npm unpublish {{pakketnaam}} {{[-f|--force]}}`

- Trek een pakket met scope in:

`npm unpublish @{{scope}}/{{pakketnaam}}`

- Geef een time-outperiode op voordat wordt ingetrokken:

`npm unpublish {{pakketnaam}} --timeout {{tijd_in_milliseconden}}`

- Simuleer wat er zou worden ingetrokken zonder het daadwerkelijk te doen:

`npm unpublish {{pakketnaam}} --dry-run`
