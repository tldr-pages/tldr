# virsh pool-start

> Start een eerder geconfigureerde maar inactieve opslagpool voor virtuele machines.
> Zie ook: `virsh pool-define-as`, `virsh pool-destroy`.
> Meer informatie: <https://manned.org/virsh>.

- Start de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`) en maak het onderliggende opslagsysteem aan als het niet bestaat:

`virsh pool-start --pool {{name|uuid}} --build`
