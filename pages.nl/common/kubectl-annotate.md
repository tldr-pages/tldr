# kubectl annotate

> Annoteer Kubernetes-resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_annotate/>.

- Annoteer een pod:

`kubectl annotate {{[po|pods]}} {{podnaam}} {{sleutel}}={{waarde}}`

- Werk een podannotatie bij door de bestaande waarde te overschrijven:

`kubectl annotate {{[po|pods]}} {{podnaam}} {{sleutel}}={{waarde}} --overwrite`

- Annoteer alle pods in een namespace met een specifieke labelselector:

`kubectl annotate {{[po|pods]}} {{sleutel}}={{waarde}} {{[-l|--selector]}} {{label_sleutel}}={{label_waarde}}`

- Toon alle annotaties van een pod:

`kubectl annotate {{[po|pods]}} {{podnaam}} --list`

- Verwijder de annotatie van een pod:

`kubectl annotate {{[po|pods]}} {{podnaam}} {{sleutel}}-`
