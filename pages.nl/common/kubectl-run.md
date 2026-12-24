# kubectl run

> Voer pods uit in Kubernetes.
> Geeft de podgenerator op om een deprecatiefout in sommige K8S-versies te voorkomen.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_run/>.

- Start een `nginx`-pod en maak poort 80 beschikbaar:

`kubectl run {{nginx-dev}} --image nginx --port 80`

- Start een `nginx`-pod en stel de omgevingsvariabele `$TEST_VAR` in:

`kubectl run {{nginx-dev}} --image nginx --env "{{TEST_VAR}}={{testing}}"`

- Simuleer het aanmaken van een `nginx`-container en toon de API-aanroepen die zouden worden gedaan:

`kubectl run {{nginx-dev}} --image nginx --dry-run={{none|server|client}}`

- Start een Ubuntu-pod interactief, herstart deze nooit en verwijder deze wanneer deze stopt:

`kubectl run {{temp-ubuntu}} --image ubuntu:22.04 --restart Never --rm -- /bin/bash`

- Start een Ubuntu-pod, vervang het standaardcommando door echo en geef eigen argumenten op:

`kubectl run {{temp-ubuntu}} --image ubuntu:22.04 --command -- echo {{argument1 argument2 ...}}`
