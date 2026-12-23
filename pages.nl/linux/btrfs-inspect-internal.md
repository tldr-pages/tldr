# btrfs inspect-internal

> Vraag interne informatie van een btrfs-bestandssysteem op.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-inspect-internal.html>.

- Toon informatie over het superblok:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-s|dump-super]}} {{pad/naar/partitie}}`

- Toon informatie over het superblok en al zijn kopieën:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-s|dump-super]}} {{[-a|--all]}} {{pad/naar/partitie}}`

- Toon de metadata-informatie van het bestandssysteem:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-t|dump-tree]}} {{pad/naar/partitie}}`

- Toon de lijst met bestanden in de `n`-de inode:

`sudo btrfs {{[i|inspect-internal]}} {{[i|inode-resolve]}} {{n}} {{pad/naar/btrfs_koppelpunt}}`

- Toon de lijst met bestanden op een opgegeven logisch adres:

`sudo btrfs {{[i|inspect-internal]}} {{[lo|logical-resolve]}} {{logisch_adres}} {{pad/naar/btrfs_koppelpunt}}`

- Toon statistieken van de root-, extent-, csum- en fs-bomen:

`sudo btrfs {{[i|inspect-internal]}} {{[t|tree-stats]}} {{pad/naar/partitie}}`
