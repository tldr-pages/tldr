# ng new

> Maak een nieuwe Angular-applicatie aan en initialiseer deze.
> Meer informatie: <https://angular.dev/cli/new>.

- Maak een nieuwe Angular-applicatie aan:

`ng {{[n|new]}} {{app_naam}}`

- Simuleer het aanmaken van een nieuwe app en toon de acties zonder bestanden aan te maken:

`ng {{[n|new]}} {{app_naam}} {{[-d|--dry-run]}}`

- Sla het genereren van unittestbestanden (`spec.ts`) over:

`ng {{[n|new]}} {{app_naam}} {{[-S|--skip-tests]}}`

- Sla de automatische pakketinstallatie over:

`ng {{[n|new]}} {{app_naam}} --skip-install`

- Sla de initialisatie van een Git-repository over:

`ng {{[n|new]}} {{app_naam}} {{[-g|--skip-git]}}`

- Configureer AI-tooling voor het project:

`ng {{[n|new]}} {{app_naam}} --ai-config {{claude|copilot|cursor|gemini|jetbrains|none|windsurf}}`

- Schakel interactieve vragen uit:

`ng {{[n|new]}} {{app_naam}} --interactive false`
