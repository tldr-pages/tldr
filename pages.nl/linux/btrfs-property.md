# btrfs property

> Toon, stel in of lijst eigenschappen van een BTRFS-bestandssysteemobject (bestanden, mappen, subvolumes, bestandssystemen of apparaten).
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-property.html>.

- Toon beschikbare eigenschappen (en beschrijvingen) voor het opgegeven btrfs-object:

`sudo btrfs {{[p|property]}} {{[l|list]}} {{pad/naar/btrfs_object}}`

- Toon alle eigenschappen van het opgegeven btrfs-object:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{pad/naar/btrfs_object}}`

- Toon de eigenschap `label` van het opgegeven btrfs-bestandssysteem of -apparaat:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{pad/naar/btrfs_bestandssysteem}} label`

- Toon alle objecttypespecifieke eigenschappen van het opgegeven btrfs-bestandssysteem of -apparaat:

`sudo btrfs {{[p|property]}} {{[g|get]}} -t {{subvol|filesystem|inode|device}} {{pad/naar/btrfs_bestandssysteem}}`

- Stel de eigenschap `compression` in voor een opgegeven btrfs-inode (bestand of map):

`sudo btrfs {{[p|property]}} {{[s|set]}} {{pad/naar/btrfs_inode}} compression {{zstd|zlib|lzo|none}}`

- Stel de eigenschap `ro` (alleen-lezen) in voor een opgegeven btrfs-subvolume:

`sudo btrfs {{[p|property]}} {{[s|set]}} {{pad/naar/btrfs_subvolume}} ro {{true|false}}`
