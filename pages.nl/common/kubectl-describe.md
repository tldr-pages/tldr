# kubectl describe

> Toon details van Kubernetes-resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_describe/>.

- Toon details van pods in een namespace:

`kubectl describe {{[po|pods]}} {{[-n|--namespace]}} {{namespace}}`

- Toon details van nodes in een namespace:

`kubectl describe {{[no|nodes]}} {{[-n|--namespace]}} {{namespace}}`

- Toon de details van een specifieke pod in een namespace:

`kubectl describe {{[po|pods]}} {{podnaam}} {{[-n|--namespace]}} {{namespace}}`

- Toon de details van een specifieke node in een namespace:

`kubectl describe {{[no|nodes]}} {{nodenaam}} {{[-n|--namespace]}} {{namespace}}`

- Toon details van Kubernetes-objecten die in een YAML-manifestbestand zijn gedefinieerd:

`kubectl describe {{[-f|--filename]}} {{pad/naar/manifest.yaml}}`
