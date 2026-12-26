# kubectl get

> Toon Kubernetes-objecten en -resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/>.

- Toon alle namespaces in het huidige cluster:

`kubectl get {{[ns|namespaces]}}`

- Toon nodes in een opgegeven namespace:

`kubectl get {{[no|nodes]}} {{[-n|--namespace]}} {{namespace}}`

- Toon pods in een opgegeven namespace:

`kubectl get {{[po|pods]}} {{[-n|--namespace]}} {{namespace}}`

- Toon deployments in een opgegeven namespace:

`kubectl get {{[deploy|deployments]}} {{[-n|--namespace]}} {{namespace}}`

- Toon services in een opgegeven namespace:

`kubectl get {{[svc|services]}} {{[-n|--namespace]}} {{namespace}}`

- Toon andere resources:

`kubectl get {{persistentvolumeclaims|secret|...}}`

- Toon alle resources in alle namespaces:

`kubectl get all {{[-A|--all-namespaces]}}`

- Toon Kubernetes-objecten die in een YAML-manifestbestand zijn gedefinieerd:

`kubectl get {{[-f|--filename]}} {{pad/naar/manifest.yaml}}`
