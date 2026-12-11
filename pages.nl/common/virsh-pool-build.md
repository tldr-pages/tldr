# virsh pool-build

> Bouw het onderliggende opslagsysteem van een opslagpool voor virtuele machines zoals gedefinieerd in het configuratiebestand in `/etc/libvirt/storage`.
> Zie ook: `virsh pool-define-as`, `virsh pool-start`.
> Meer informatie: <https://manned.org/virsh>.

- Bouw de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`):

`virsh pool-build --pool {{name|uuid}}`
