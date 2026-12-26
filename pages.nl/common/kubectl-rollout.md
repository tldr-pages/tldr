# kubectl rollout

> Beheer de uitrol van een Kubernetes-resource (deployments, daemonsets en statefulsets).
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/>.

- Start een rollende herstart van een resource:

`kubectl rollout restart {{resourcetype}}/{{resourcenaam}}`

- Volg de status van de rollende update van een resource:

`kubectl rollout status {{resourcetype}}/{{resourcenaam}}`

- Draai een resource terug naar de vorige revisie:

`kubectl rollout undo {{resourcetype}}/{{resourcenaam}}`

- Bekijk de uitrolgeschiedenis van een resource:

`kubectl rollout history {{resourcetype}}/{{resourcenaam}}`
