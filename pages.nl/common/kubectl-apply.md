# kubectl apply

> Beheer applicaties via bestanden die Kubernetes-resources definiëren.
> Maak resources in een cluster aan en werk ze bij.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/>.

- Pas een configuratie toe op een resource via de bestandsnaam:

`kubectl apply {{[-f|--filename]}} {{path/to/file}}`

- Pas een configuratie toe op een resource vanuit `kustomization.yaml` in een map:

`kubectl apply {{[-k|--kustomize]}} {{pad/naar/map}}`

- Pas een configuratie toe op een resource via `stdin`:

`{{cat pod.json}} | kubectl apply {{[-f|--filename]}} -`

- Bewerk de nieuwste last-applied-configuration-annotaties van resources in de standaardeditor:

`kubectl apply edit-last-applied {{[-f|--filename]}} {{path/to/file}}`

- Stel de nieuwste last-applied-configuration-annotaties in zodat deze overeenkomen met de inhoud van een bestand:

`kubectl apply set-last-applied {{[-f|--filename]}} {{path/to/file}}`

- Bekijk de nieuwste last-applied-configuration-annotaties via type/naam of bestand:

`kubectl apply view-last-applied {{[-f|--filename]}} {{path/to/file}}`
