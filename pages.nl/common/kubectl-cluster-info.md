# kubectl cluster-info

> Toon endpointinformatie over de Kubernetes-master en services in het cluster.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_cluster-info/>.

- Toon basisinformatie over het cluster:

`kubectl cluster-info`

- Dump de huidige clusterstatus naar `stdout` (voor debuggen):

`kubectl cluster-info dump`

- Dump de clusterstatus naar een map:

`kubectl cluster-info dump --output-directory {{pad/naar/map}}`

- Gebruik een specifieke kubeconfig-context:

`kubectl cluster-info --context {{contextnaam}}`
