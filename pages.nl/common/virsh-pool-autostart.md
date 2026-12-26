# virsh pool-autostart

> Schakel automatisch starten van een opslagpool voor virtuele machines in of uit.
> Meer informatie: <https://manned.org/virsh>.

- Schakel automatisch starten in voor de opslagpool die is opgegeven met naam of UUID (te bepalen met `virsh pool-list`):

`virsh pool-autostart --pool {{name|uuid}}`

- Schakel automatisch starten uit voor de opslagpool die is opgegeven met naam of UUID:

`virsh pool-autostart --pool {{name|uuid}} --disable`
