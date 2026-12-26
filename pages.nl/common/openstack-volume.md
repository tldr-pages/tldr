# openstack volume

> Beheer OpenStack-volumes.
> De OpenStack Block Storage-service, ook wel OpenStack Cinder genoemd, levert volumes aan Nova-vm's, Ironic-bare-metalhosts, containers en andere.
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/volume.html>.

- Toon volumes:

`openstack volume list --all-projects`

- Toon de details van een volume:

`openstack volume show {{volume_id}}`

- Maak een nieuw volume aan:

`openstack volume create --size {{grootte_in_GB}} --image {{image_id}} --snapshot {{snapshot_id}} {{--bootable|--non-bootable}} {{volume_naam}}`

- Verwijder volume(s):

`openstack volume delete {{volume_id1 volume_id2 ...}}`

- Migreer een volume naar een nieuwe host:

`openstack volume migrate --host {{host_hostnaam}} {{instance_id}}`

- Stel volume-eigenschappen in:

`openstack volume set --name {{volume_nieuwe_naam}} --size {{volume_nieuwe_grootte}} {{--attached|--detached}} {{--bootable|--non-bootable}} {{volume_id}}`
