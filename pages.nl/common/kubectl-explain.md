# kubectl explain

> Toon de documentatie van een Kubernetes API-resource, inclusief beschikbare velden en beschrijvingen.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_explain/>.

- Toon de documentatie van een resource:

`kubectl explain {{pods|nodes|deployments|...}}`

- Toon de documentatie van een subresource of veld van een object:

`kubectl explain {{pod.spec.containers}}`

- Toon de documentatie van een specifieke resource met versie:

`kubectl explain {{ingress.v1.networking.k8s.io}}`

- Toon alle velden van een resource recursief:

`kubectl explain {{[po|pods]}} --recursive`

- Toon de help:

`kubectl explain --help`
