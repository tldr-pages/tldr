# kubeadm

> Interface voor het aanmaken en beheren van Kubernetes-clusters.
> Meer informatie: <https://kubernetes.io/docs/reference/setup-tools/kubeadm/>.

- Maak een Kubernetes-control-plane aan:

`kubeadm init`

- Bootstrap een Kubernetes-workernode en voeg deze toe aan een cluster:

`kubeadm join --token {{token}}`

- Maak een nieuw bootstrap-token aan met een TTL van 12 uur:

`kubeadm token create --ttl {{12h0m0s}}`

- Controleer of het Kubernetes-cluster geüpgraded kan worden en welke versies beschikbaar zijn:

`kubeadm upgrade plan`

- Upgrade het Kubernetes-cluster naar een opgegeven versie:

`kubeadm upgrade apply {{versie}}`

- Bekijk de kubeadm-ConfigMap met de configuratie van het cluster:

`kubeadm config view`

- Maak wijzigingen ongedaan die door 'kubeadm init' of 'kubeadm join' aan de host zijn gemaakt:

`kubeadm reset`
