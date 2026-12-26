# kubectl attach

> Koppel aan een proces dat al draait in een bestaande container.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_attach/>.

- Toon de uitvoer van een pod:

`kubectl attach {{podnaam}}`

- Toon de uitvoer van een container in de opgegeven pod:

`kubectl attach {{podnaam}} {{[-c|--container]}} {{containernaam}}`

- Toon de uitvoer van de eerste pod van een replica set:

`kubectl attach {{[rs|replicaset]}}/{{replicasetnaam}}`

- Maak een interactieve sessie met een pod:

`kubectl attach {{podnaam}} {{[-it|--stdin --tty]}}`

- Maak een interactieve sessie met een specifieke container van een pod:

`kubectl attach {{podnaam}} {{[-c|--container]}} {{containernaam}} {{[-it|--stdin --tty]}}`
