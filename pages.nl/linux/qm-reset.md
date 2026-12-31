# qm reset

> Reset een virtuele machine in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_reset>.

- Reset een virtuele machine:

`qm reset {{100}}`

- Reset een virtuele machine en sla de vergrendeling over (alleen root kan deze optie gebruiken):

`qm reset {{100}} --skiplock {{true}}`
