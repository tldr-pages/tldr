# qm migrate

> Migreer een virtuele machine.
> Wordt gebruikt om een nieuwe migratietaak aan te maken.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_migrate>.

- Migreer een specifieke virtuele machine:

`qm {{[mi|migrate]}} {{100}} {{doel}}`

- Overschrijf de huidige I/O-bandbreedtelimiet met 10 KiB/s:

`qm {{[mi|migrate]}} {{100}} {{doel}} --bwlimit 10`

- Sta migratie toe van virtuele machines die lokale apparaten gebruiken (alleen root):

`qm {{[mi|migrate]}} {{100}} {{doel}} --force true`

- Gebruik online/live-migratie als een virtuele machine draait:

`qm {{[mi|migrate]}} {{100}} {{doel}} --online true`

- Schakel live opslagmigratie in voor lokale schijven:

`qm {{[mi|migrate]}} {{100}} {{doel}} --with-local-disks true`
