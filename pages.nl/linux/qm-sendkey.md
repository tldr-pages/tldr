# qm sendkey

> Stuur een QEMU-monitor-toetsgebeurtenis naar een virtuele machine.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_sendkey>.

- Stuur de opgegeven toetsgebeurtenis naar een specifieke virtuele machine:

`qm {{[sen|sendkey]}} {{100}} {{sleutel}}`

- Sta de root-gebruiker toe toetsgebeurtenissen te sturen en vergrendelingen te negeren:

`qm {{[sen|sendkey]}} --skiplock {{true}} {{100}} {{sleutel}}`
