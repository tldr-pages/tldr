# az devops

> Beheer Azure DevOps-organisaties.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/devops>.

- Stel het Personal Access Token (PAT) in om in te loggen bij een bepaalde organisatie:

`az devops login {{[--org|--organization]}} {{organization_url}}`

- Open een project in de browser:

`az devops project show {{[-p|--project]}} {{project_naam}} --open`

- Toon de leden van een specifiek team dat aan een bepaald project werkt:

`az devops team list-member {{[-p|--project]}} {{project_naam}} --team {{team_naam}}`

- Controleer de huidige configuratie van de Azure DevOps CLI:

`az devops configure {{[-l|--list]}}`

- Configureer het gedrag van de Azure DevOps CLI door een standaardproject en een standaardorganisatie in te stellen:

`az devops configure {{[-d|--defaults]}} project={{project_naam}} organization={{organization_url}}`
