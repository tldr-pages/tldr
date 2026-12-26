# openstack network

> Beheer OpenStack-netwerkresources.
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/network.html>.

- Toon alle netwerken:

`openstack network list`

- Toon de details van een netwerk:

`openstack network show {{netwerk_id_of_naam}}`

- Maak een nieuw netwerk aan met een opgegeven naam:

`openstack network create {{netwerk_naam}}`

- Verwijder een netwerk:

`openstack network delete {{netwerk_id_of_naam}}`

- Schakel een netwerk in:

`openstack network set --enable {{netwerk_id_of_naam}}`

- Schakel een netwerk uit:

`openstack network set --disable {{netwerk_id_of_naam}}`
