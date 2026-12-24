# kubectl patch

> Обновлять ресурсы Kubernetes новыми значениями.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_patch/>.

- Частично обновить секрет, используя JSON-патч стратегического слияния, для удаления финализатора:

`kubectl patch secrets {{имя_секрета}} {{[-p|--patch]}} '{"metadata":{"finalizers": []\}\}' --type merge`

- Частично обновить секрет, используя YAML-патч стратегического слияния, для удаления финализатора:

`kubectl patch secrets {{имя_секрета}} {{[-p|--patch]}} $'metadata:\n finalizers: []' --type merge`

- Частично обновить контейнер пода, используя JSON-патч с позиционными массивами:

`kubectl patch {{[po|pods]}} {{имя_пода}} --type 'json' {{[-p|--patch]}} '[{"op": "replace", "path": "/spec/containers/0/image", "value":"{{новое_значение_образа}}"}]'`

- Обновить реплики развёртывания через подресурс scale, используя JSON-патч стратегического слияния:

`kubectl patch {{[deploy|deployments]}} {{имя_развёртывания}} --subresource 'scale' --type 'merge' {{[-p|--patch]}} '{"spec":{"replicas":{{количество_реплик}}\}\}'`
