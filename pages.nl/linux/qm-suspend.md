# qm suspend

> Onderbreek een virtuele machine (VM) in de Proxmox Virtual Environment (PVE).
> Gebruik de opties `--skiplock` en `--skiplockstorage` met voorzichtigheid, omdat ze in bepaalde situaties tot gegevenscorruptie kunnen leiden.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_suspend>.

- Onderbreek een virtuele machine op ID:

`qm {{[su|suspend]}} {{100}} {{geheel_getal}}`

- Sla de vergrendelingscontrole over bij het onderbreken van de VM:

`qm {{[su|suspend]}} {{100}} {{geheel_getal}} --skiplock`

- Sla de vergrendelingscontrole voor opslag over bij het onderbreken van de VM:

`qm {{[su|suspend]}} {{100}} {{geheel_getal}} --skiplockstorage`
