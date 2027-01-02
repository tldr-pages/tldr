# qm delsnapshot

> Verwijder snapshots van virtuele machines.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_delsnapshot>.

- Verwijder een snapshot:

`qm {{[del|delsnapshot]}} {{100}} {{snapshot_naam}}`

- Verwijder een snapshot uit een configuratiebestand (ook als het verwijderen van de schijfsnapshot mislukt):

`qm {{[del|delsnapshot]}} {{100}} {{snapshot_naam}} --force 1`
