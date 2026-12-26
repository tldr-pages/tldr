# az pipelines

> Beheer Azure Pipelines-resources.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/pipelines>.

- Maak een nieuwe Azure Pipeline aan (YAML-gebaseerd):

`az pipelines create {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}} --name {{pipeline_naam}} --description {{beschrijving}} --repository {{repository_naam}} --branch {{branch_naam}}`

- Verwijder een specifieke pipeline:

`az pipelines delete {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}} --id {{pipeline_id}}`

- Toon pipelines:

`az pipelines list {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}}`

- Zet een specifieke pipeline in de wachtrij om uit te voeren:

`az pipelines run {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}} --name {{pipeline_naam}}`

- Toon de details van een specifieke pipeline:

`az pipelines show {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}} --name {{pipeline_naam}}`

- Werk een specifieke pipeline bij:

`az pipelines update {{[--org|--organization]}} {{organization_url}} {{[-p|--project]}} {{project_naam}} --name {{pipeline_naam}} --new-name {{nieuwe_pipeline_naam}} --new-folder-path {{user1/production_pipelines}}`

- Toon alle agents in een pool:

`az pipelines agent list {{[--org|--organization]}} {{organization_url}} --pool-id {{agentpool}}`
