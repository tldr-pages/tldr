# kubectl edit

> Bewerk Kubernetes-resources.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_edit/>.

- Bewerk een pod in de standaard-namespace:

`kubectl edit {{[po|pods]}}/{{podnaam}}`

- Bewerk een deployment in de standaard-namespace:

`kubectl edit {{[deploy|deployment]}}/{{deploymentnaam}}`

- Bewerk een service in de standaard-namespace:

`kubectl edit {{[svc|service]}}/{{servicenaam}}`

- Bewerk alle items van een bepaalde resource in een bepaalde namespace:

`kubectl edit {{resource}} {{[-n|--namespace]}} {{namespace}}`

- Bewerk een resource met een specifieke editor:

`KUBE_EDITOR={{nano}} kubectl edit {{resource}}/{{resourcenaam}}`

- Bewerk een resource in JSON-formaat:

`kubectl edit {{resource}}/{{resourcenaam}} {{[-o|--output]}} json`
