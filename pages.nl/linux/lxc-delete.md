# lxc delete

> Verwijder LXD-instanties en -snapshots.
> Meer informatie: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/delete/>.

- Verwijder een gestopte instantie:

`lxc delete {{instantie_naam}}`

- Verwijder meerdere gestopte instanties:

`lxc delete {{instantie_naam1 instantie_naam2 ...}}`

- Verwijder een instantie en stop deze eerst als deze draait:

`lxc delete {{[-f|--force]}} {{instantie_naam}}`

- Verwijder een instantie na om bevestiging te hebben gevraagd:

`lxc delete {{[-i|--interactive]}} {{instantie_naam}}`

- Verwijder een snapshot van een instantie:

`lxc delete {{instantie_naam}}/{{snapshot_naam}}`
