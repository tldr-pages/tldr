# qm destroy

> Vernietig een virtuele machine in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_destroy>.

- Vernietig een specifieke virtuele machine:

`qm {{[des|destroy]}} {{100}}`

- Vernietig alle schijven die niet expliciet in de configuratie van een specifieke virtuele machine worden genoemd:

`qm {{[des|destroy]}} {{100}} --destroy-unreferenced-disks`

- Vernietig een virtuele machine en verwijder deze van alle locaties (inventaris, back-uptaken, high-availabilitybeheerders, enz.):

`qm {{[des|destroy]}} {{100}} --purge`

- Vernietig een specifieke virtuele machine en negeer vergrendelingen om de vernietiging af te dwingen:

`sudo qm {{[des|destroy]}} {{100}} --skiplock`
