# openstack subnet

> Beheer OpenStack-subnetten (IP-adresblokken binnen een netwerk).
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/subnet.html>.

- Toon alle subnetten:

`openstack subnet list`

- Toon de details van een specifiek subnet:

`openstack subnet show {{subnet_id_of_naam}}`

- Toon subnetten die aan een netwerk zijn gekoppeld:

`openstack subnet list --network {{netwerk_id_of_naam}}`

- Maak een subnet aan met subnetbereik `192.168.0.0/24` in een opgegeven netwerk:

`openstack subnet create --network {{netwerk_id_of_naam}} --subnet-range 192.168.0.0/24 {{subnet_naam}}`

- Verwijder een subnet:

`openstack subnet delete {{subnet_id_of_naam}}`

- Werk een subnet bij met DNS `8.8.8.8` en geef het een nieuwe naam:

`openstack subnet set --dns-nameserver 8.8.8.8 --name {{nieuwe_subnet_naam}} {{subnet_id}}`
