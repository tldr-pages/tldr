# kubectl auth

> Inspecteer toegangsrechten in een Kubernetes-cluster.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_auth/>.

- Controleer of de huidige gebruiker alle acties op alle resources in een specifieke namespace mag uitvoeren:

`kubectl auth can-i '*' '*' {{[-n|--namespace]}} {{namespace}}`

- Controleer of de huidige gebruiker een specifiek werkwoord op een specifieke resource mag uitvoeren:

`kubectl auth can-i {{werkwoord}} {{resource}} {{[-n|--namespace]}} {{namespace}}`

- Controleer of een specifieke gebruiker of serviceaccount een actie op een resource mag uitvoeren:

`kubectl auth can-i {{werkwoord}} {{resource}} {{[-n|--namespace]}} {{namespace}} --as {{gebruiker_of_sa}}`

- Toon alle acties die de huidige gebruiker in een namespace mag uitvoeren:

`kubectl auth can-i --list {{[-n|--namespace]}} {{namespace}}`
