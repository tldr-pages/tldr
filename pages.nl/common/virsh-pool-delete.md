# virsh pool-delete

> Verwijder het onderliggende opslagsysteem van een inactieve opslagpool voor virtuele machines.
> Zie ook: `virsh pool-destroy`, `virsh pool-undefine`.
> Meer informatie: <https://manned.org/virsh>.

- Verwijder het onderliggende opslagsysteem van de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`):

`virsh pool-delete --pool {{name|uuid}}`
