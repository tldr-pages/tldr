# kubectl kustomize

> Bouw een set Kubernetes-resources met een `kustomization.yaml`-bestand.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_kustomize/>.

- Bouw resources vanuit de huidige map:

`kubectl kustomize`

- Bouw resources vanuit een specifieke map:

`kubectl kustomize {{pad/naar/map}}`

- Bouw resources vanaf een externe URL:

`kubectl kustomize {{https://github.com/user/repo/path}}`

- Bouw resources en sla op in een bestand:

`kubectl kustomize {{pad/naar/map}} >{{uitvoer.yaml}}`

- Bouw resources met uitgeschakelde load restrictor:

`kubectl kustomize --load-restrictor {{LoadRestrictionsNone}} {{pad/naar/map}}`
