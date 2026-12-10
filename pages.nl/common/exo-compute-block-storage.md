# exo compute block-storage

> Beheer de Exoscale Block Storage-service.
> Meer informatie: <https://community.exoscale.com/product/storage/block-storage/>.

- Maak een Block Storage-volume van 20 GB aan:

`exo compute block-storage create {{volume_naam}} --size 20 {{[-z|--zone]}} {{zone}}`

- Toon Block Storage-volumes:

`exo compute block-storage list`

- Koppel een Block Storage-volume aan een Compute-instance:

`exo compute block-storage attach {{volume_naam|id}} {{instance_naam|id}} {{[-z|--zone]}} {{zone}}`

- Ontkoppel een Block Storage-volume geforceerd (vereist geen bevestiging):

`exo compute block-storage detach {{volume_naam|id}} {{[-z|--zone]}} {{zone}} {{[-f|--force]}}`

- Maak een snapshot van een Block Storage-volume:

`exo compute block-storage snapshot create {{volume_naam|id}} --name {{snapshot_naam}} {{[-z|--zone]}} {{zone}}`

- Maak een Block Storage-volume aan op basis van een snapshot:

`exo compute block-storage create {{volume_naam}} --snapshot {{snapshot_naam|id}} {{[-z|--zone]}} {{zone}}`

- Werk een bestaand Block Storage-volume bij met een nieuwe naam en een nieuwe volumegrootte van 30 GB:

`exo compute block-storage update {{volume_naam|id}} --size 30 --name {{nieuwe_naam}}`
