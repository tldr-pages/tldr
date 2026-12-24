# kubectl cp

> Kopieer bestanden en mappen tussen een lokaal bestandssysteem en een container in een pod.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_cp/>.

- Kopieer een lokaal bestand of een lokale map naar een pod:

`kubectl cp {{pad/naar/lokaal_bestand}} {{podnaam}}:/{{pad/naar/bestand_in_pod}}`

- Kopieer een lokaal bestand of een lokale map naar een pod in een specifieke namespace:

`kubectl cp {{pad/naar/lokaal_bestand}} {{namespace}}/{{podnaam}}:/{{pad/naar/bestand_in_pod}}`

- Kopieer een bestand of map van een pod naar de lokale machine:

`kubectl cp {{namespace}}/{{podnaam}}:/{{pad/naar/bestand_in_pod}} {{pad/naar/lokaal_bestand}}`

- Kopieer een bestand of map naar een specifieke container in een pod:

`kubectl cp {{pad/naar/lokaal_bestand}} {{podnaam}}:/{{pad/naar/bestand_in_pod}} {{[-c|--container]}} {{containernaam}}`

- Kopieer een bestand of map naar een pod zonder eigenaar en rechten te behouden:

`kubectl cp {{pad/naar/lokaal_bestand}} {{namespace}}/{{podnaam}}:/{{pad/naar/bestand_in_pod}} --no-preserve`

- Kopieer een lokaal bestand of een lokale map naar een pod met nieuwe pogingen bij falen:

`kubectl cp {{pad/naar/lokaal_bestand}} {{podnaam}}:/{{pad/naar/bestand_in_pod}} --retries {{3}}`
