# k9s

> Bekijk en beheer Kubernetes-clusters.
> Meer informatie: <https://k9scli.io/topics/commands/>.

- Beheer een cluster met een kubeconfig-context:

`k9s --context {{kubeconfig_contextnaam}}`

- Beheer een cluster in alleen-lezen-modus (alle commando's die wijzigingen kunnen veroorzaken worden uitgeschakeld):

`k9s --readonly --cluster {{clusternaam}}`

- Beheer een cluster met een opgegeven Kubernetes-namespace:

`k9s {{[-n|--namespace]}} {{kubernetes_namespace}} --cluster {{clusternaam}}`

- Beheer een cluster door k9s in de podweergave te starten en debuglogging in te schakelen:

`k9s {{[-c|--command]}} {{pod}} {{[-l|--logLevel]}} debug --cluster {{clusternaam}}`
