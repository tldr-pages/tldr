# kubectl uncordon

> Markeer een node als plannbaar, zodat er nieuwe pods aan kunnen worden toegewezen.
> Zie ook: `kubectl cordon`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_uncordon/>.

- Markeer een node als plannbaar:

`kubectl uncordon {{nodenaam}}`

- Markeer meerdere nodes als plannbaar:

`kubectl uncordon {{nodenaam1 nodenaam2 ...}}`

- Markeer een node als plannbaar in een specifieke context:

`kubectl uncordon {{nodenaam}} --context {{contextnaam}}`

- Markeer nodes die overeenkomen met een labelselector als plannbaar:

`kubectl uncordon {{[-l|--selector]}} {{label_sleutel}}={{label_waarde}}`

- Simuleer de wijzigingen zonder de nodes echt weer vrij te geven (uncordon):

`kubectl uncordon {{nodenaam}} --dry-run={{none|server|client}}`
