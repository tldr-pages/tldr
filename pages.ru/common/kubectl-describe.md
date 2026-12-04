# kubectl describe

> Показывать детали ресурсов Kubernetes.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_describe/>.

- Показать детали подов в пространстве имён:

`kubectl describe {{[po|pods]}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать детали узлов в пространстве имён:

`kubectl describe {{[no|nodes]}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать детали конкретного пода в пространстве имён:

`kubectl describe {{[po|pods]}} {{имя_пода}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать детали конкретного узла в пространстве имён:

`kubectl describe {{[no|nodes]}} {{имя_узла}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать детали объектов Kubernetes, определённых в YAML-файле манифеста:

`kubectl describe {{[-f|--filename]}} {{путь/к/манифесту.yaml}}`
