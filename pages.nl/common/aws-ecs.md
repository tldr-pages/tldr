# aws ecs

> Beheer Elastic Container Service (ECS)-clusters.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/ecs/>.

- Toon taakdefinities:

`aws ecs list-task-definitions`

- Beschrijf een taakdefinitie:

`aws ecs describe-task-definition --task-definition {{taakdefinitie}}`

- Maak een taakdefinitie aan of maak een revisie:

`aws ecs register-task-definition --cli-input-json file://{{pad/naar/bestand.json}}`

- Deregistreer een taakdefinitie en markeer deze als INACTIVE:

`aws ecs deregister-task-definition --task-definition {{taakdefinitie}}:{{revisienummer}}`

- Toon services in een specifiek cluster:

`aws ecs list-services --cluster {{cluster_naam}}`

- Beschrijf een of meer services in een cluster:

`aws ecs describe-services --services {{service_naam}} {{service_naam}} --cluster {{cluster_naam}}`

- Werk een service bij en forceer een nieuwe deployment:

`aws ecs update-service --cluster {{cluster_naam}} --service {{service_naam}} --task-definition {{taakdefinitie_arn}} --force-new-deployment`

- Wacht tot een of meer services slagen:

`aws ecs wait services-stable --cluster {{cluster_naam}} --services {{service_naam}} {{service_naam}}`
