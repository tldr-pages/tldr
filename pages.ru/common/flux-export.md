# flux export

> Экспортировать ресурсы Flux в формате YAML.
> Больше информации: <https://fluxcd.io/flux/cmd/flux_export/>.

- Экспортировать Kustomization:

`flux export kustomization {{имя_kustomization}}`

- Экспортировать все ресурсы Kustomization и сохранить их в файл:

`flux export kustomization --all >{{путь/к/kustomizations.yaml}}`

- Экспортировать источник GitRepository, включая учётные данные:

`flux export source git {{имя_источника}} --with-credentials`

- Экспортировать все источники GitRepository:

`flux export source git --all`

- Экспортировать HelmRelease:

`flux export helmrelease {{имя_релиза}}`
