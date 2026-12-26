# exo compute

> Beheer Exoscale Compute-resources.
> Sommige subopdrachten zoals `instance` hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://community.exoscale.com/product/>.

- Maak snel een Exoscale Compute-resource aan (bijv. instance, Security Group, SKS-cluster, ...):

`exo compute {{resource_type}} create {{resource_naam}}`

- Toon Exoscale Compute-instancetypen:

`exo compute instance-type list`

- Registreer een nieuwe SSH-sleutel waarmee toegang tot Compute-instances mogelijk is:

`exo compute ssh-key register {{sleutel_naam}} {{publieke_sleutel_bestand}}`

- Maak een Compute-instance aan met een daarop geïnstalleerde SSH-sleutel:

`exo compute instance create {{instance_naam}} {{ssh_sleutel_naam}}`

- Registreer een nieuw Compute-instancesjabloon op basis van een snapshot van een Compute-instance (handig wanneer je snel een replica van een Compute-instance wilt aanmaken):

`exo compute instance template register {{sjabloon_naam}} --from-snapshot {{snapshot_id}}`

- Voeg een nieuwe regel toe aan een bestaande Security Group:

`exo compute security-group rule add {{security_group_naam|id}} --description '{{Sta SSH-toegang toe}}' --flow {{ingress}} --port {{22}} --network {{0.0.0.0/0}}`

- Beheer de services van een bestaande Network Load Balancer:

`exo compute load-balancer service add {{load_balancer_naam|id}} {{service_naam}} --port {{service_poort}}`
