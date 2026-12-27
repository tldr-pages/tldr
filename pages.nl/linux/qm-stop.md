# qm stop

> Stop een virtuele machine.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_stop>.

- Stop een virtuele machine onmiddellijk:

`qm stop {{100}}`

- Stop een virtuele machine en wacht maximaal 10 seconden:

`qm stop {{100}} --timeout 10`

- Stop een virtuele machine en sla de vergrendeling over (alleen root kan deze optie gebruiken):

`qm stop {{100}} --skiplock true`

- Stop een virtuele machine en deactiveer de opslagvolumes niet:

`qm stop {{100}} --keepActive true`
