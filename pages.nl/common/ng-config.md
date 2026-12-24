# ng config

> Gebruik JSON-padnotatie (camelCase) om werkruimte- of projectconfiguraties te bewerken, zoals buildopties.
> Meer informatie: <https://angular.dev/cli/config>.

- Toon alle configuratiewaarden:

`ng config`

- Toon een specifieke configuratiewaarde:

`ng config projects.{{project_naam}}.prefix`

- Stel een configuratiewaarde in:

`ng config projects.{{project_naam}}.prefix {{waarde}}`

- Schakel CLI-analyses globaal uit:

`ng config cli.analytics disabled {{[-g|--global]}}`

- Stel een globale configuratiewaarde in (let op: dit beïnvloedt alle Angular-projecten):

`ng config projects.{{project_naam}}.prefix {{waarde}} {{[-g|--global]}}`
