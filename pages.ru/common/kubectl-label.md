# kubectl label

> Помечать ресурсы Kubernetes.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_label/>.

- Пометить под:

`kubectl label {{[po|pods]}} {{имя_пода}} {{ключ}}={{значение}}`

- Обновить метку пода, перезаписав существующее значение:

`kubectl label {{[po|pods]}} {{имя_пода}} {{ключ}}={{значение}} --overwrite`

- Пометить все поды в пространстве имён:

`kubectl label {{[po|pods]}} {{ключ}}={{значение}} --all`

- Пометить под, определённый файлом определения пода:

`kubectl label {{[-f|--filename]}} {{файл_определения_пода}} {{ключ}}={{значение}}`

- Удалить метку с пода:

`kubectl label {{[po|pods]}} {{имя_пода}} {{ключ}}-`
