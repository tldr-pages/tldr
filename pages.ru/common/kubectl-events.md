# kubectl events

> Показывать события ресурсов.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_events/>.

- Показать события в пространстве имён по умолчанию:

`kubectl events`

- Показать события во всех пространствах имён:

`kubectl events {{[-A|--all-namespaces]}}`

- Наблюдать за событиями в определённом пространстве имён:

`kubectl events {{[-w|--watch]}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать события для пода в определённом пространстве имён:

`kubectl events --for {{pod}}/{{имя_пода}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать события для ресурса в определённом пространстве имён:

`kubectl events --for {{ресурс}}/{{имя_ресурса}} {{[-n|--namespace]}} {{пространство_имён}}`

- Показать события типа `Warning` или `Normal`:

`kubectl events --types Warning,Normal`

- Вывести события в формате YAML:

`kubectl events {{[-o|--output]}} yaml`
