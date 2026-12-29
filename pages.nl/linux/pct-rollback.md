# pct rollback

> Herstel een specifieke snapshot.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_rollback>.

- Herstel een snapshot:

`pct {{[ro|rollback]}} {{100}} {{snapshot_naam}}`

- Start de container zodra de snapshot is hersteld:

`pct {{[ro|rollback]}} {{100}} {{snapshot_naam}} --start`
