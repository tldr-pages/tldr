# pct config

> Toon de configuratie van een container.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_config>.

- Toon de opgeslagen configuratie:

`pct {{[conf|config]}} {{100}}`

- Toon de actieve configuratie zonder openstaande wijzigingen:

`pct {{[conf|config]}} {{100}} --current`

- Toon de configuratie van een specifieke snapshot:

`pct {{[conf|config]}} {{100}} --snapshot {{snapshot_naam}}`
