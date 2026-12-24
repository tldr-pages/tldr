# minikube

> Draai Kubernetes lokaal.
> Meer informatie: <https://minikube.sigs.k8s.io/docs/>.

- Start het cluster:

`minikube start`

- Toon het IP-adres van het cluster:

`minikube ip`

- Open een service met de naam `my_service` die via een nodepoort beschikbaar is en toon de URL:

`minikube service {{mijn_service}} --url`

- Open het Kubernetes-dashboard in een browser:

`minikube dashboard`

- Stop het draaiende cluster:

`minikube stop`

- Verwijder het cluster:

`minikube delete`

- Verbind met LoadBalancer-services:

`minikube tunnel`
