# ng lint

> Controleer de code van een Angular-project op stijl en fouten met de geconfigureerde linter.
> Opmerking: Linten vereist instelling via `ng add`.
> Meer informatie: <https://angular.dev/cli/lint>.

- Lint alle projecten in de werkruimte:

`ng lint`

- Lint een specifiek project:

`ng lint {{project_naam}}`

- Los lintfouten automatisch op:

`ng lint {{project_naam}} --fix`

- Geef een succesvolle afsluitcode terug, ook als er lintfouten zijn gevonden:

`ng lint {{project_naam}} --force`

- Gebruik een specifiek uitvoerformaat:

`ng lint {{project_naam}} --format {{stylish|json|...}}`
