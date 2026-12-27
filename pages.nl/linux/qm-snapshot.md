# qm snapshot

> Maak snapshots van virtuele machines aan.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_snapshot>.

- Maak een snapshot van een specifieke virtuele machine aan (de naam moet met een letter beginnen):

`qm {{[sn|snapshot]}} {{100}} {{snapshot_naam}}`

- Maak een snapshot aan met een specifieke beschrijving:

`qm {{[sn|snapshot]}} {{100}} {{snapshot_naam}} --description {{beschrijving}}`

- Maak een snapshot aan inclusief de status van de draaiende virtuele machine:

`qm {{[sn|snapshot]}} {{100}} {{snapshot_naam}} --description {{beschrijving}} --vmstate 1`

- Toon snapshots van een VM:

`qm {{[lists|listsnapshot]}} {{100}}`

- Zet de status van een specifieke VM terug naar een opgegeven snapshot:

`qm {{[ro|rollback]}} {{100}} {{snapshot_naam}}`
