# virsh snapshot-list

> Toon beschikbare snapshots.
> Meer informatie: <https://manned.org/virsh>.

- Toon alle snapshots en hun basisinformatie:

`sudo virsh snapshot-list "{{vm_naam}}"`

- Toon alle snapshots in een boomstructuur:

`sudo virsh snapshot-list "{{vm_naam}}" --tree`

- Toon de help:

`virsh snapshot-list --help`
