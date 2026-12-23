# flux delete

> Удалять источники и ресурсы в Flux.
> Больше информации: <https://fluxcd.io/flux/cmd/flux_delete/>.

- Удалить Kustomization:

`flux delete kustomization {{имя_kustomization}}`

- Удалить Kustomization без запроса подтверждения:

`flux delete kustomization {{имя_kustomization}} {{[-s|--silent]}}`

- Удалить HelmRelease:

`flux delete helmrelease {{имя_релиза}}`

- Удалить источник GitRepository:

`flux delete source git {{имя_источника}}`

- Удалить источник HelmRepository:

`flux delete source helm {{имя_источника}}`
