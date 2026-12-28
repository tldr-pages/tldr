# kubectl

> Voer commando's uit op Kubernetes-clusters.
> Sommige subcommando's, zoals `run`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/>.

- Toon informatie over een resource met meer details:

`kubectl get {{pods|service|deployment|ingress|...}} {{[-o|--output]}} wide`

- Werk de opgegeven pod bij met het label `unhealthy` en de waarde `true`:

`kubectl label pods {{naam}} unhealthy=true`

- Toon alle resources van verschillende typen:

`kubectl get all`

- Toon het resourcegebruik (CPU/geheugen/opslag) van nodes of pods:

`kubectl top {{pods|nodes}}`

- Toon het adres van de master- en clusterservices:

`kubectl cluster-info`

- Toon een uitleg van een specifiek veld:

`kubectl explain {{pods.spec.containers}}`

- Toon de logs van een container in een pod of opgegeven resource:

`kubectl logs {{podnaam}}`

- Voer een commando uit in een bestaande pod:

`kubectl exec {{podnaam}} -- {{ls /}}`
