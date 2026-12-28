# btrfs subvolume

> Beheer btrfs-subvolumes en -snapshots.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-subvolume.html>.

- Maak een nieuw leeg subvolume aan:

`sudo btrfs {{[su|subvolume]}} {{[c|create]}} {{pad/naar/nieuw_subvolume}}`

- Toon alle subvolumes en snapshots in het opgegeven bestandssysteem:

`sudo btrfs {{[su|subvolume]}} {{[l|list]}} {{pad/naar/btrfs_bestandssysteem}}`

- Verwijder een subvolume:

`sudo btrfs {{[su|subvolume]}} {{[d|delete]}} {{pad/naar/subvolume}}`

- Maak een alleen-lezen snapshot ([r]ead-only) van een bestaand subvolume aan:

`sudo btrfs {{[su|subvolume]}} {{[sn|snapshot]}} -r {{pad/naar/bron_subvolume}} {{pad/naar/doel}}`

- Maak een lees-schrijf-snapshot van een bestaand subvolume aan:

`sudo btrfs {{[su|subvolume]}} {{[sn|snapshot]}} {{pad/naar/bron_subvolume}} {{pad/naar/doel}}`

- Toon gedetailleerde informatie over een subvolume:

`sudo btrfs {{[su|subvolume]}} {{[sh|show]}} {{pad/naar/subvolume}}`
