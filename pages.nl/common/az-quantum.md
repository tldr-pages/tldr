# az quantum

> Beheer Azure Quantum-werkruimtes en dien quantumtaken in bij providers (preview, vereist de quantum-extensie).
> Meer informatie: <https://learn.microsoft.com/cli/azure/quantum>.

- Maak een nieuwe Azure Quantum-werkruimte aan:

`az quantum workspace create {{[-g|--resource-group]}} {{ResourceGroup}} {{[-l|--location]}} {{locatie}} {{[-w|--workspace-name]}} {{Workspace}} {{[-a|--storage-account]}} {{MyStorageAccountName}}`

- Toon alle Azure Quantum-werkruimtes:

`az quantum workspace list`

- Stel een standaard Azure Quantum-werkruimte in:

`az quantum workspace set {{[-g|--resource-group]}} {{ResourceGroup}} {{[-w|--workspace-name]}} {{Workspace}}`

- Dien een QIR-quantumtaak in bij een target:

`az quantum job submit {{[-g|--resource-group]}} {{ResourceGroup}} {{[-w|--workspace-name]}} {{Workspace}} {{[-l|--location]}} {{locatie}} {{[-t|--target-id]}} {{doel_id}} --job-name {{taak}} --job-input-file {{QirBitcode.bc}} --job-input-format {{qir.v1}}`

- Toon alle taken in een Quantum-werkruimte:

`az quantum job list {{[-g|--resource-group]}} {{ResourceGroup}} {{[-l|--location]}} {{locatie}} {{[-w|--workspace-name]}} {{Workspace}}`

- Toon de uitvoer van een quantumtaak:

`az quantum job output {{[-g|--resource-group]}} {{ResourceGroup}} {{[-w|--workspace-name]}} {{Workspace}} --job-id {{taak}}`

- Toon beschikbare aanbiedingen van providers in een locatie:

`az quantum offerings list {{[-l|--location]}} {{locatie}}`

- Stel een standaardtarget in voor het indienen van taken:

`az quantum target set {{[-t|--target-id]}} {{doel_id}}`
