# flux reconcile

> Запускать согласование источников и ресурсов Flux.
> Больше информации: <https://fluxcd.io/flux/cmd/flux_reconcile/>.

- Запустить согласование источника GitRepository:

`flux reconcile source git {{имя_источника}}`

- Запустить согласование Kustomization:

`flux reconcile kustomization {{имя_kustomization}}`

- Запустить согласование Kustomization и его источника:

`flux reconcile kustomization {{имя_kustomization}} --with-source`

- Запустить согласование HelmRelease:

`flux reconcile helmrelease {{имя_релиза}}`

- Запустить согласование HelmRelease и его источника:

`flux reconcile helmrelease {{имя_релиза}} --with-source`
