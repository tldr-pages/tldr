# qm cleanup

> Ruim resources op in QEMU/KVM Virtual Machine Manager, zoals tap-apparaten, vGPU's, enz.
> Wordt aangeroepen nadat een VM is afgesloten, gecrasht is, enz.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_cleanup>.

- Ruim resources op:

`qm {{[cle|cleanup]}} {{100}} {{true|false}} {{true|false}}`

- Geef aan het systeem aan dat de VM niet netjes is afgesloten:

`qm {{[cle|cleanup]}} {{100}} false {{true|false}}`

- Geef aan het systeem aan dat het afsluiten door de gast is aangevraagd:

`qm {{[cle|cleanup]}} {{100}} {{true|false}} true`
