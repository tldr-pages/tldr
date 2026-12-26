# az repos

> Beheer Azure DevOps-repos.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/repos>.

- Toon alle repos in een specifiek project:

`az repos list {{[-p|--project]}} {{project_naam}}`

- Voeg een beleid toe aan een specifieke branch van een specifieke repository om basis-merges te beperken:

`az repos policy merge-strategy create --repository-id {{repository_id_in_repos_list}} --branch {{branch_naam}} --blocking --enabled --allow-no-fast-forward false --allow-rebase true --allow-rebase-merge true --allow-squash true`

- Voeg buildvalidatie toe aan een specifieke repository, met een bestaande buildpipeline, die automatisch wordt geactiveerd bij een bronupdate:

`az repos policy build create --repository-id {{repository_id}} --build-definition-id {{build_pipeline_id}} --branch main --blocking --enabled --queue-on-source-update-only true --display-name {{naam}} --valid-duration {{minuten}}`

- Toon alle actieve Pull Requests van een specifieke repository binnen een specifiek project:

`az repos pr list {{[-p|--project]}} {{project_naam}} {{[-r|--repository]}} {{repository_naam}} --status active`
