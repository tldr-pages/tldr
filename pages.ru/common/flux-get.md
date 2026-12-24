# flux get

> Показывать статус ресурсов Flux.
> Больше информации: <https://fluxcd.io/flux/cmd/flux_get/>.

- Показать все ресурсы и их статусы во всех пространствах имён:

`flux get all {{[-A|--all-namespaces]}}`

- Показать все Kustomization и их статусы:

`flux get kustomizations`

- Показать все Kustomization с информацией об источнике:

`flux get kustomizations --show-source`

- Показать все HelmRelease:

`flux get helmreleases`

- Показать все источники GitRepository:

`flux get sources git`

- Начать отслеживание изменений Kustomization:

`flux get kustomizations {{[-w|--watch]}}`
