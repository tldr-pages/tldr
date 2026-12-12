# virsh pool-info

> Toon informatie over een opslagpool voor virtuele machines.
> Meer informatie: <https://manned.org/virsh>.

- Toon de naam, UUID, status, persistentietype, autostartstatus, capaciteit, toegewezen ruimte en beschikbare ruimte van de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`):

`virsh pool-info --pool {{name|uuid}}`
