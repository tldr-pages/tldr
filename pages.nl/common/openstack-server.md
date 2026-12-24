# openstack server

> Beheer OpenStack-virtuele machines.
> De OpenStack Compute-service, ook wel OpenStack Nova genoemd, host en beheert voornamelijk cloudcomputingsystemen.
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/server.html>.

- Toon servers:

`openstack server list`

- Start server(s):

`openstack server start {{instance_id1 instance_id2 ...}}`

- Stop server(s):

`openstack server stop {{instance_id1 instance_id2 ...}}`

- Maak een nieuwe server aan:

`openstack server create --image {{image_id}} --flavor {{flavor_id}} --network {{netwerk_id}} --wait {{server_naam}}`

- Verwijder server(s):

`openstack server delete {{instance_id1 instance_id2 ...}}`

- Migreer een server naar een andere host:

`openstack server migrate --live {{host_hostnaam}} {{--shared-migration|--block-migration}} --wait {{instance_id}}`

- Voer een zachte of harde reset uit op de server:

`openstack server reboot {{--soft|--hard}} --wait {{instance_id}}`
