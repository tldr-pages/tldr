# qm config

> Toon de configuratie van de virtuele machine met de openstaande configuratiewijzigingen toegepast.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_config>.

- Toon de configuratie van de virtuele machine:

`qm {{[co|config]}} {{100}}`

- Toon de huidige configuratiewaarden in plaats van de openstaande waarden van de virtuele machine:

`qm {{[co|config]}} --current {{true}} {{100}}`

- Haal de configuratiewaarden op uit de opgegeven snapshot:

`qm {{[co|config]}} --snapshot {{snapshot_naam}} {{100}}`
