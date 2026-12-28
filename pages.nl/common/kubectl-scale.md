# kubectl scale

> Stel een nieuwe grootte in voor een deployment, replica set, replication controller of stateful set.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_scale/>.

- Schaal een replica set:

`kubectl scale --replicas {{aantal_replicas}} rs/{{replicanaam}}`

- Schaal een resource die door een bestand wordt geïdentificeerd:

`kubectl scale --replicas {{aantal_replicas}} {{[-f|--filename]}} {{pad/naar/bestand.yml}}`

- Schaal een deployment op basis van het huidige aantal replica's:

`kubectl scale --replicas {{aantal_replicas}} --current-replicas {{huidige_replicas}} {{[deploy|deployment]}}/{{deploymentnaam}}`
