# openstack flavor

> Beheer OpenStack-instance-flavors (virtuele hardwaresjablonen).
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/flavor.html>.

- Toon alle flavors:

`openstack flavor list`

- Toon de details van een flavor:

`openstack flavor show {{flavor_id_of_naam}}`

- Maak een nieuwe flavor aan met 2 vCPU's, 4 GB RAM en 20 GB schijfruimte:

`openstack flavor create {{flavor_naam}} --vcpus 2 --ram 4096 --disk 20`

- Verwijder een flavor:

`openstack flavor delete {{flavor_id_of_naam}}`

- Maak een flavor aan met 10 GB tijdelijke schijfruimte en 512 MB swapruimte:

`openstack flavor create {{flavor_naam}} --vcpus 4 --ram 8192 --disk 40 --ephemeral 10 --swap 512`
