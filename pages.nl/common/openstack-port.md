# openstack port

> Beheer OpenStack-netwerkpoorten (virtuele netwerkinterfaces).
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/port.html>.

- Toon alle poorten:

`openstack port list`

- Toon gedetailleerde informatie over een specifieke poort:

`openstack port show {{poort_id_of_naam}}`

- Maak een poort aan op een specifiek netwerk:

`openstack port create --network {{netwerk_id_of_naam}} {{poort_naam}}`

- Maak een poort aan en wijs er een vast IP-adres `192.168.1.50` aan toe:

`openstack port create --network {{netwerk_id}} --fixed-ip subnet={{subnet_id}},ip-address=192.168.1.50 {{poort_naam}}`

- Verwijder een poort:

`openstack port delete {{poort_id_of_naam}}`
