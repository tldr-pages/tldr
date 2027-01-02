# kubectl logs

> Toon logs van containers in een pod.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/>.

- Toon logs van een pod met één container:

`kubectl logs {{podnaam}}`

- Toon logs van een opgegeven container in een pod:

`kubectl logs {{[-c|--container]}} {{containernaam}} {{podnaam}}`

- Toon logs van alle containers in een pod:

`kubectl logs --all-containers={{true}} {{podnaam}}`

- Volg podlogs live:

`kubectl logs {{[-f|--follow]}} {{podnaam}}`

- Toon podlogs die nieuwer zijn dan een relatieve tijd zoals `10s`, `5m` of `1h`:

`kubectl logs --since {{relatieve_tijd}} {{podnaam}}`

- Toon de 10 meest recente logs in een pod:

`kubectl logs --tail 10 {{podnaam}}`

- Toon alle podlogs van een opgegeven deployment:

`kubectl logs {{[deploy|deployment]}}/{{deploymentnaam}} --all-pods`
