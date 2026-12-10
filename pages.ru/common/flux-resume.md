# flux resume

> Возобновлять приостановленные ресурсы Flux.
> Больше информации: <https://fluxcd.io/flux/cmd/flux_resume/>.

- Возобновить согласование для Kustomization:

`flux resume kustomization {{имя_kustomization}}`

- Возобновить согласование для всех Kustomization в пространстве имён:

`flux resume kustomization --all`

- Возобновить согласование для HelmRelease:

`flux resume helmrelease {{имя_релиза}}`

- Возобновить согласование для источника GitRepository:

`flux resume source git {{имя_источника}}`

- Возобновить согласование для ресурса ImageUpdateAutomation:

`flux resume image update {{имя_автоматизации}}`
