# qm shutdown

> Sluit een virtuele machine af in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_shutdown>.

- Sluit een virtuele machine af:

`qm {{[shu|shutdown]}} {{100}}`

- Sluit een virtuele machine af na maximaal 10 seconden wachten:

`qm {{[shu|shutdown]}} {{100}} --timeout 10`

- Sluit een virtuele machine af en deactiveer de opslagvolumes niet:

`qm {{[shu|shutdown]}} {{100}} --keepActive true`

- Sluit een virtuele machine af en sla de vergrendeling over (alleen root kan deze optie gebruiken):

`qm {{[shu|shutdown]}} {{100}} --skiplock true`

- Stop en sluit een virtuele machine af:

`qm {{[shu|shutdown]}} {{100}} --forceStop true`
