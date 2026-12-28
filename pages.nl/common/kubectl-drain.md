# kubectl drain

> Leeg een node ter voorbereiding op onderhoud door deze als niet-plannbaar te markeren en alle pods te verwijderen.
> Zie ook: `kubectl cordon`, `kubectl uncordon`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_drain/>.

- Leeg een node:

`kubectl drain {{nodenaam}}`

- Leeg een node en negeer pods die door een DaemonSet worden beheerd:

`kubectl drain {{nodenaam}} --ignore-daemonsets`

- Leeg een node en verwijder pods die emptyDir-volumes gebruiken (lokale gegevens gaan verloren):

`kubectl drain {{nodenaam}} --ignore-daemonsets --delete-emptydir-data`

- Leeg een node en forceer het verwijderen van pods die niet door een controller worden beheerd:

`kubectl drain {{nodenaam}} --force`

- Leeg een node met een eigen respijtperiode voor het beëindigen van pods:

`kubectl drain {{nodenaam}} --grace-period {{seconden}}`

- Leeg een node en verwijder alleen pods die overeenkomen met een labelselector:

`kubectl drain {{nodenaam}} --pod-selector {{label_sleutel}}={{label_waarde}}`

- Leeg een node met een time-out:

`kubectl drain {{nodenaam}} --timeout {{duur}}`

- Simuleer het legen zonder pods echt te verwijderen:

`kubectl drain {{nodenaam}} --dry-run={{none|server|client}}`
