# kubectl create

> Maak een resource aan vanuit een bestand of vanuit `stdin`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/>.

- Maak een resource aan met het resourcedefinitiebestand:

`kubectl create {{[-f|--filename]}} {{pad/naar/bestand.yml}}`

- Maak een resource aan vanuit `stdin`:

`kubectl create {{[-f|--filename]}} -`

- Maak een deployment aan:

`kubectl create {{[deploy|deployment]}} {{deploymentnaam}} --image {{image}}`

- Maak een deployment aan met replica's:

`kubectl create {{[deploy|deployment]}} {{deploymentnaam}} --image {{image}} --replicas {{aantal_replicas}}`

- Maak een service aan:

`kubectl create {{[svc|service]}} {{servicetype}} {{servicenaam}} --tcp {{poort}}:{{doelpoort}}`

- Maak een namespace aan:

`kubectl create {{[ns|namespace]}} {{namespacenaam}}`
