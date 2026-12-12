# kubectl config

> Управлять файлами конфигурации Kubernetes (kubeconfig) для доступа к кластерам через `kubectl` или API Kubernetes.
> По умолчанию Kubernetes получает конфигурацию из `${HOME}/.kube/config`.
> Смотрите также: `kubectx`, `kubens`.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_config/>.

- Показать все контексты в файле kubeconfig по умолчанию:

`kubectl config get-contexts`

- Показать все кластеры/контексты/пользователей в пользовательском файле kubeconfig:

`kubectl config {{get-clusters|get-contexts|get-users}} --kubeconfig {{путь/к/kubeconfig.yaml}}`

- Показать текущий контекст:

`kubectl config current-context`

- Установить пространство имён по умолчанию для текущего контекста:

`kubectl config set-context --current --namespace {{пространство_имён}}`

- Переключиться на другой контекст:

`kubectl config {{[use|use-context]}} {{имя_контекста}}`

- Удалить кластеры/контексты/пользователей:

`kubectl config {{delete-cluster|delete-context|delete-user}} {{кластер|контекст|пользователь}}`

- Постоянно добавить пользовательские файлы kubeconfig:

`export KUBECONFIG="{{путь/к/kubeconfig1.yaml}}:{{путь/к/kubeconfig2.yaml}}"`
