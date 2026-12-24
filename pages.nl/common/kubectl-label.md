# kubectl label

> Label Kubernetes-resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_label/>.

- Label een pod:

`kubectl label {{[po|pods]}} {{podnaam}} {{sleutel}}={{waarde}}`

- Werk een podlabel bij door de bestaande waarde te overschrijven:

`kubectl label {{[po|pods]}} {{podnaam}} {{sleutel}}={{waarde}} --overwrite`

- Label alle pods in de namespace:

`kubectl label {{[po|pods]}} {{sleutel}}={{waarde}} --all`

- Label een pod die door het poddefinitiebestand wordt geïdentificeerd:

`kubectl label {{[-f|--filename]}} {{pod_definitiebestand}} {{sleutel}}={{waarde}}`

- Verwijder het label van een pod:

`kubectl label {{[po|pods]}} {{podnaam}} {{sleutel}}-`
