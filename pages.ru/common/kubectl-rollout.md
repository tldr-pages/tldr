# kubectl rollout

> Управлять развёртыванием ресурса Kubernetes (deployments, daemonsets и statefulsets).
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/>.

- Запустить последовательный перезапуск ресурса:

`kubectl rollout restart {{тип_ресурса}}/{{имя_ресурса}}`

- Начать наблюдение за статусом последовательного обновления ресурса:

`kubectl rollout status {{тип_ресурса}}/{{имя_ресурса}}`

- Откатить ресурс к предыдущей ревизии:

`kubectl rollout undo {{тип_ресурса}}/{{имя_ресурса}}`

- Показать историю развёртывания ресурса:

`kubectl rollout history {{тип_ресурса}}/{{имя_ресурса}}`
