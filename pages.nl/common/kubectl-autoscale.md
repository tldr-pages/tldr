# kubectl autoscale

> Maak een autoscaler aan die het aantal pods slim schaalt op basis van de vraag in het Kubernetes-cluster.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_autoscale/>.

- Schaal een deployment automatisch zonder opgegeven doel-CPU-gebruik:

`kubectl autoscale {{[deploy|deployment]}} {{deploymentnaam}} --min {{min_aantal_replicas}} --max {{max_aantal_replicas}}`

- Schaal een deployment automatisch met doel-CPU-gebruik:

`kubectl autoscale {{[deploy|deployment]}} {{deploymentnaam}} --max {{max_aantal_replicas}} --cpu-percent {{doel_cpu}}`
