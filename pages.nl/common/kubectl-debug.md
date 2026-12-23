# kubectl debug

> Debug clusterresources met interactieve debugcontainers.
> Meer informatie: <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_debug/>.

- Maak een interactieve debugsessie in een pod aan en koppel er direct aan:

`kubectl debug {{podnaam}} {{[-it|--stdin --tty]}} --image busybox`

- Maak een debugcontainer aan met een eigen image en naam:

`kubectl debug --image {{image}} {{[-c|--container]}} {{containernaam}} {{podnaam}}`

- Maak een interactieve debugsessie op een node aan en koppel er direct aan (de container draait in de namespaces van de host en het bestandssysteem van de host wordt op `/host` aangekoppeld):

`kubectl debug node/{{nodenaam}} {{[-it|--stdin --tty]}} --image busybox`

- Maak een kopie van een pod aan en voeg er een debugcontainer aan toe:

`kubectl debug {{podnaam}} {{[-it|--stdin --tty]}} --image {{image}} --copy-to {{podkopienaam}}`

- Maak een kopie van een pod aan en wijzig het commando van een specifieke container:

`kubectl debug {{podnaam}} {{[-it|--stdin --tty]}} --copy-to {{podkopienaam}} --container {{containernaam}} -- {{commando}}`

- Maak een kopie van een pod aan en wijzig de image van een specifieke container:

`kubectl debug {{podnaam}} --copy-to {{podkopienaam}} --set-image {{containernaam}}={{image}}`

- Maak een kopie van een pod aan en wijzig alle containerimages:

`kubectl debug {{podnaam}} --copy-to {{podkopienaam}} --set-image '*={{image}}'`

- Maak een tijdelijke debugcontainer aan en richt je op een specifieke container (handig voor het debuggen van distroless-containers):

`kubectl debug {{podnaam}} {{[-it|--stdin --tty]}} --image {{image}} --target {{doelcontainernaam}}`
