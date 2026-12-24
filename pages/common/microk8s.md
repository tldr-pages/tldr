# microk8s

> Lightweight Kubernetes for workstations, edge devices and small clusters.
> More information: <https://canonical.com/microk8s/docs/command-reference>.

- Wait until the cluster is ready and show its status and addons:

`microk8s status {{[-w|--wait-ready]}}`

- Start or stop the cluster:

`microk8s {{start|stop}}`

- Enable one or more addons:

`microk8s enable {{addon1 addon2 ...}}`

- Disable one or more addons:

`microk8s disable {{addon1 addon2 ...}}`

- List all pods in all namespaces using the bundled `kubectl`:

`microk8s kubectl get pods {{[-A|--all-namespaces]}}`

- Export the kubeconfig to use the cluster with an external `kubectl`:

`microk8s config > {{path/to/kubeconfig}}`

- Generate a token and print the command to add a new node to this cluster:

`microk8s add-node`

- Join this machine to an existing cluster as a worker node:

`microk8s join {{ip_address}}:25000/{{token}} --worker`
