# qm reboot

> Herstart een virtuele machine door deze af te sluiten en na het toepassen van openstaande wijzigingen opnieuw te starten.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_reboot>.

- Herstart een virtuele machine:

`qm {{[reb|reboot]}} {{100}}`

- Herstart een virtuele machine na maximaal 10 seconden wachten:

`qm {{[reb|reboot]}} {{100}} --timeout 10`
