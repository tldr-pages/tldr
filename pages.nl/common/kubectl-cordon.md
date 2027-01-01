# kubectl cordon

> Markeer een node als niet-planbaar, zodat er geen nieuwe pods aan worden toegewezen.
> Zie ook: `kubectl uncordon`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_cordon/>.

- Markeer een node als niet-planbaar:

`kubectl cordon {{nodenaam}}`

- Markeer meerdere nodes als niet-planbaar:

`kubectl cordon {{nodenaam1 nodenaam2 ...}}`

- Markeer een node als niet-planbaar in een specifieke context:

`kubectl cordon {{nodenaam}} --context {{contextnaam}}`

- Markeer nodes die overeenkomen met een labelselector als niet-planbaar:

`kubectl cordon {{[-l|--selector]}} {{label_sleutel}}={{label_waarde}}`

- Simuleer de wijzigingen zonder de nodes echt af te zonderen (cordon):

`kubectl cordon {{nodenaam}} --dry-run={{none|server|client}}`
