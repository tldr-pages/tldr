# kubectl delete

> Verwijder Kubernetes-resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_delete/>.

- Verwijder een specifieke pod:

`kubectl delete {{[po|pods]}} {{podnaam}}`

- Verwijder een specifieke deployment:

`kubectl delete {{[deploy|deployments]}} {{deploymentnaam}}`

- Verwijder een specifieke node:

`kubectl delete {{[no|nodes]}} {{nodenaam}}`

- Verwijder alle pods in een opgegeven namespace:

`kubectl delete {{[po|pods]}} --all {{[-n|--namespace]}} {{namespace}}`

- Verwijder alle deployments en services in een opgegeven namespace:

`kubectl delete {{[deploy|deployments]}},{{[svc|services]}} --all {{[-n|--namespace]}} {{namespace}}`

- Verwijder alle nodes:

`kubectl delete {{[no|nodes]}} --all`

- Verwijder resources die in een YAML-manifest zijn gedefinieerd:

`kubectl delete {{[-f|--filename]}} {{pad/naar/manifest.yaml}}`
