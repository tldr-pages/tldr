# ng test

> Voer unittests uit in een project.
> Opmerking: Sommige commando's vereisen mogelijk extra pakketten zoals Vitest.
> Meer informatie: <https://angular.dev/cli/test>.

- Voer unittests uit:

`ng {{[t|test]}}`

- Voer unittests uit met een specifieke configuratie:

`ng {{[t|test]}} {{[-c|--configuration]}} {{development|production|...}}`

- Geef de browsers op die voor het uitvoeren van tests worden gebruikt:

`ng {{[t|test]}} --browsers {{firefox|webkit|chromium}}`

- Schakel codedekking in:

`ng {{[t|test]}} --coverage`

- Genereer een dekkingsrapport in een specifiek formaat:

`ng {{[t|test]}} --coverage --coverage-reporters {{cobertura|html|json|...}}`

- Schakel de debugmodus voor tests in:

`ng {{[t|test]}} --debug`

- Toon alle gevonden testbestanden zonder te bouwen of tests uit te voeren:

`ng {{[t|test]}} --list-tests`
