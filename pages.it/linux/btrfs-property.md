# btrfs property

> Ottieni, imposta o elenca le proprietà di un oggetto di un filesystem BTRFS (file, directory, sottovolumi, filesystem o dispositivi).
> Maggiori informazioni: <https://btrfs.readthedocs.io/en/latest/btrfs-property.html>.

- Elenca le proprietà disponibili (e le descrizioni) per l'oggetto btrfs dato:

`sudo btrfs {{[p|property]}} {{[l|list]}} {{percorso/dell/oggetto_btrfs}}`

- Ottieni tutte le proprietà per l'oggetto btrfs dato:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{percorso/dell/oggetto_btrfs}}`

- Ottieni la proprietà `label` per il filesystem o dispositivo btrfs dato:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{percorso/del/filesystem_btrfs}} label`

- Ottieni tutte le proprietà specifiche del tipo di oggetto per il filesystem o dispositivo btrfs dato:

`sudo btrfs {{[p|property]}} {{[g|get]}} -t {{subvol|filesystem|inode|device}} {{percorso/del/filesystem_btrfs}}`

- Imposta la proprietà `compression` per un dato inode btrfs (file o directory):

`sudo btrfs {{[p|property]}} {{[s|set]}} {{percorso/dell/inode_btrfs}} compression {{zstd|zlib|lzo|none}}`

- Imposta la proprietà `ro` (sola lettura) per un dato sottovolume btrfs:

`sudo btrfs {{[p|property]}} {{[s|set]}} {{percorso/del/sottovolume_btrfs}} ro {{true|false}}`
