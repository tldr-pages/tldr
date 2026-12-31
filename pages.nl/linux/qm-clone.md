# qm clone

> Maak een kopie van een virtuele machine in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_clone>.

- Kopieer een virtuele machine:

`qm clone {{100}} {{101}}`

- Kopieer een virtuele machine met een specifieke naam:

`qm clone {{100}} {{101}} --name {{naam}}`

- Kopieer een virtuele machine met een specifieke beschrijving:

`qm clone {{100}} {{101}} --description {{beschrijving}}`

- Kopieer een virtuele machine en maak een volledige kopie van alle schijven:

`qm clone {{100}} {{101}} --full`

- Kopieer een virtuele machine met een specifiek formaat voor bestandsopslag (vereist `--full`):

`qm clone {{100}} {{101}} --full --format {{qcow2|raw|vmdk}}`

- Kopieer een virtuele machine en voeg deze toe aan een specifieke pool:

`qm clone {{100}} {{101}} --pool {{pool_naam}}`
