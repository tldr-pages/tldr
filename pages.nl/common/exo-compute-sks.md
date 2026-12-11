# exo compute sks

> Beheer de Exoscale Scalable Kubernetes Service (SKS).
> Meer informatie: <https://community.exoscale.com/product/compute/containers/>.

- Toon de ondersteunde SKS-clusterversies:

`exo compute sks versions`

- Maak een nieuw SKS-cluster aan:

`exo compute sks create {{cluster_naam}} {{[-z|--zone]}} {{zone}}`

- Toon alle SKS-clusters:

`exo compute sks list`

- Genereer een Kubernetes-kubeconfig-bestand voor een SKS-cluster dat na 1800 seconden verloopt:

`exo compute sks kubeconfig {{cluster_naam|id}} {{gebruiker}} --ttl 1800 {{[-z|--zone]}} {{zone}}`

- Maak een Nodepool met 3 nodes aan en voeg deze toe aan een SKS-cluster:

`exo compute sks nodepool add {{cluster_naam|id}} {{nodepool_naam}} --size 3 {{[-z|--zone]}} {{zone}}`

- Verwijder een Nodepool uit een SKS-cluster:

`exo compute sks nodepool delete {{cluster_naam|id}} {{nodepool_naam|id}}`

- Verwijder een Node uit een Nodepool in een SKS-cluster (evict):

`exo compute sks nodepool evict {{cluster_naam|id}} {{nodepool_naam|id}} {{node_naam|id}}`

- Schakel de Exoscale CSI-driver in voor een bestaand SKS-cluster:

`exo compute sks update {{cluster_naam|id}} --enable-csi-addon {{[-z|--zone]}} {{zone}}`
