# kubectl cordon

> Markeer een node als niet-plannbaar, zodat er geen nieuwe pods aan worden toegewezen.
> Zie ook: `kubectl uncordon`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_cordon/>.

- Markeer een node als niet-plannbaar:

`kubectl cordon {{nodenaam}}`

- Markeer meerdere nodes als niet-plannbaar:

`kubectl cordon {{nodenaam1 nodenaam2 ...}}`

- Markeer een node als niet-plannbaar in een specifieke context:

`kubectl cordon {{nodenaam}} --context {{contextnaam}}`

- Markeer nodes die overeenkomen met een labelselector als niet-plannbaar:

`kubectl cordon {{[-l|--selector]}} {{label_sleutel}}={{label_waarde}}`

- Simuleer de wijzigingen zonder de nodes echt af te zonderen (cordon):

`kubectl cordon {{nodenaam}} --dry-run={{none|server|client}}`
