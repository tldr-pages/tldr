# pct fsck

> Voer een bestandssysteemcontrole uit op een containervolume.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_fsck>.

- Controleer alle volumes van een container:

`pct fsck {{100}}`

- Geef op welk volume gecontroleerd moet worden:

`pct fsck {{100}} --device {{mp0|mp1|rootfs|...}}`
