# kind

> Draai lokale Kubernetes-clusters met Docker-container-"nodes".
> Ontworpen voor het testen van Kubernetes zelf, maar bruikbaar voor lokale ontwikkeling of continue integratie.
> Meer informatie: <https://github.com/kubernetes-sigs/kind>.

- Maak een lokaal Kubernetes-cluster aan:

`kind create cluster --name {{clusternaam}}`

- Verwijder een of meer clusters:

`kind delete clusters {{clusternaam}}`

- Toon details over clusters, nodes of de kubeconfig:

`kind get {{clusters|nodes|kubeconfig}}`

- Exporteer de kubeconfig of de logs:

`kind export {{kubeconfig|logs}}`
