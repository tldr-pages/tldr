# minikube start

> Start `minikube` met verschillende configuraties.
> Meer informatie: <https://minikube.sigs.k8s.io/docs/commands/start/>.

- Start `minikube` met een specifieke Kubernetes-versie:

`minikube start --kubernetes-version {{v1.24.0}}`

- Start `minikube` met specifieke resourcetoewijzingen (bijv. geheugen en CPU):

`minikube start --memory {{2048}} --cpus {{2}}`

- Start `minikube` met een specifiek stuurprogramma (bijv. VirtualBox):

`minikube start --driver {{virtualbox}}`

- Start `minikube` op de achtergrond (headless-modus):

`minikube start --background`

- Start `minikube` met eigen add-ons (bijv. de metrics server):

`minikube start --addons {{metrics-server}}`
