# kubectl wait

> Wacht tot resource(s) een bepaalde status bereiken.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_wait/>.

- Wacht tot een deployment beschikbaar is:

`kubectl wait --for condition=available deployment/{{deploymentnaam}}`

- Wacht tot alle pods met een bepaald [l]abel gereed zijn:

`kubectl wait --for condition=ready {{[po|pods]}} {{[-l|--selector]}} {{label_sleutel}}={{label_waarde}}`

- Wacht tot een pod is verwijderd:

`kubectl wait --for delete {{[po|pods]}} {{podnaam}}`

- Wacht tot een job is voltooid, binnen 120 seconden (als niet op tijd aan de voorwaarde wordt voldaan, is de afsluitstatus niet-succesvol):

`kubectl wait --for condition=complete job/{{jobnaam}} --timeout 120s`
