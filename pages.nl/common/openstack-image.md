# openstack image

> De OpenStack Image-service, ook wel OpenStack Glance genoemd, stelt gebruikers in staat om databronnen te uploaden en te vinden die bedoeld zijn voor gebruik met andere services.
> Meer informatie: <https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/image-v2.html>.

- Toon beschikbare images:

`openstack image list {{--private|--shared|--all}}`

- Toon de details van een image:

`openstack image show --human-readable {{image_id}}`

- Maak een image aan/upload een image:

`openstack image create --file {{pad/naar/bestand}} {{--private|--shared|--all}} {{image_naam}}`

- Verwijder image(s):

`openstack image delete {{image_id1 image_id2 ...}}`

- Sla een image lokaal op:

`openstack image save --file {{bestandsnaam}} {{image_id}}`
