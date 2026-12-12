# kubectl run

> Запускать поды в Kubernetes.
> Указывает генератор подов во избежание ошибки устаревания в некоторых версиях K8S.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_run/>.

- Запустить под `nginx` и открыть порт 80:

`kubectl run {{nginx-dev}} --image nginx --port 80`

- Запустить под `nginx`, установив переменную окружения `$TEST_VAR`:

`kubectl run {{nginx-dev}} --image nginx --env "{{TEST_VAR}}={{testing}}"`

- Симулировать создание контейнера `nginx`, показав вызовы API, которые были бы выполнены:

`kubectl run {{nginx-dev}} --image nginx --dry-run={{none|server|client}}`

- Запустить под Ubuntu в интерактивном режиме без перезапуска и с удалением при выходе:

`kubectl run {{temp-ubuntu}} --image ubuntu:22.04 --restart Never --rm -- /bin/bash`

- Запустить под Ubuntu, переопределив команду по умолчанию на echo и указав пользовательские аргументы:

`kubectl run {{temp-ubuntu}} --image ubuntu:22.04 --command -- echo {{аргумент1 аргумент2 ...}}`
