# kubectl config

> Beheer Kubernetes-configuratiebestanden (kubeconfig) voor toegang tot clusters via `kubectl` of de Kubernetes API.
> Standaard haalt Kubernetes de configuratie uit `${HOME}/.kube/config`.
> Zie ook: `kubectx`, `kubens`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_config/>.

- Toon alle contexten in het standaard kubeconfig-bestand:

`kubectl config get-contexts`

- Toon alle clusters/contexten/gebruikers in een eigen kubeconfig-bestand:

`kubectl config {{get-clusters|get-contexts|get-users}} --kubeconfig {{pad/naar/kubeconfig.yaml}}`

- Toon de huidige context:

`kubectl config current-context`

- Stel de standaard-namespace van de huidige context in:

`kubectl config set-context --current --namespace {{namespace}}`

- Schakel naar een andere context:

`kubectl config {{[use|use-context]}} {{contextnaam}}`

- Verwijder clusters/contexten/gebruikers:

`kubectl config {{delete-cluster|delete-context|delete-user}} {{cluster|context|user}}`

- Voeg eigen kubeconfig-bestanden permanent toe:

`export KUBECONFIG="{{pad/naar/kubeconfig1.yaml}}:{{pad/naar/kubeconfig2.yaml}}"`
