# virsh snapshot-delete

> Verwijder een snapshot.
> Meer informatie: <https://manned.org/virsh>.

- Verwijder een snapshot en voeg deze samen met de onderliggende snapshots:

`sudo virsh snapshot-delete "{{vm_naam}}" "{{snapshotnaam}}"`

- Verwijder alleen de metadata en laat de inhoud van de snapshot intact:

`sudo virsh snapshot-delete "{{vm_naam}}" "{{snapshotnaam}}" --metadata`

- Toon de help:

`virsh snapshot-delete --help`
