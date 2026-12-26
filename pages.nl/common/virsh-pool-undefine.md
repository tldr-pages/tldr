# virsh pool-undefine

> Verwijder het configuratiebestand in `/etc/libvirt/storage` van een gestopte opslagpool voor virtuele machines.
> Zie ook: `virsh pool-destroy`.
> Meer informatie: <https://manned.org/virsh>.

- Verwijder de configuratie van de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`):

`virsh pool-undefine --pool {{name|uuid}}`
