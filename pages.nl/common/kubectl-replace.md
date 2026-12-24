# kubectl replace

> Vervang een resource via een bestand of `stdin`.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_replace/>.

- Vervang de resource met het resourcedefinitiebestand:

`kubectl replace {{[-f|--filename]}} {{pad/naar/bestand.yml}}`

- Vervang de resource met de invoer die via `stdin` wordt doorgegeven:

`kubectl replace {{[-f|--filename]}} -`

- Forceer vervangen: verwijder de resource en maak deze opnieuw aan:

`kubectl replace {{[-f|--filename]}} {{pad/naar/bestand.yml}} --force`
