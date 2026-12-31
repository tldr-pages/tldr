# qm start

> Start een virtuele machine in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_start>.

- Start een specifieke virtuele machine:

`qm start {{100}}`

- Geef het QEMU-machinetype op (d.w.z. de te emuleren CPU):

`qm start {{100}} --machine {{q35}}`

- Start een specifieke virtuele machine met een time-out van 60 seconden:

`qm start {{100}} --timeout 60`
