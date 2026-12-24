# virsh list

> Toon de ID, naam en status van virtuele machines.
> Meer informatie: <https://manned.org/virsh>.

- Toon informatie over draaiende virtuele machines:

`virsh list`

- Toon informatie over virtuele machines, ongeacht de status:

`virsh list --all`

- Toon informatie over virtuele machines met automatisch starten ingeschakeld of uitgeschakeld:

`virsh list --all --{{autostart|no-autostart}}`

- Toon informatie over virtuele machines met of zonder snapshots:

`virsh list --all --{{with-snapshot|without-snapshot}}`
