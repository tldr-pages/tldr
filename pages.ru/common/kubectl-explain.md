# kubectl explain

> Показывать документацию ресурса API Kubernetes, включая доступные поля и описания.
> Больше информации: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_explain/>.

- Показать документацию для ресурса:

`kubectl explain {{pods|nodes|deployments|...}}`

- Показать документацию для подресурса или поля объекта:

`kubectl explain {{pod.spec.containers}}`

- Показать документацию для определённого версионированного ресурса:

`kubectl explain {{ingress.v1.networking.k8s.io}}`

- Показать все поля рекурсивно для ресурса:

`kubectl explain {{[po|pods]}} --recursive`

- Показать справку:

`kubectl explain --help`
