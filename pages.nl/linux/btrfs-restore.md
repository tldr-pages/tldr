# btrfs restore

> Probeer bestanden te redden van een beschadigd btrfs-bestandssysteem.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-restore.html>.

- Herstel alle bestanden van een btrfs-bestandssysteem naar een opgegeven map:

`sudo btrfs {{[rest|restore]}} {{pad/naar/btrfs_apparaat}} {{pad/naar/doelmap}}`

- Simuleer een herstel en toon de bestanden die van een btrfs-bestandssysteem zouden worden hersteld:

`sudo btrfs {{[rest|restore]}} {{[-D|--dry-run]}} {{pad/naar/btrfs_apparaat}} {{pad/naar/doelmap}}`

- Herstel bestanden die overeenkomen met een opgegeven `regex` (hoofdletterongevoelig, [c]ase-insensitive) van een btrfs-bestandssysteem (alle bovenliggende mappen van de doelbestanden moeten ook overeenkomen):

`sudo btrfs {{[rest|restore]}} --path-regex {{regex}} -c {{pad/naar/btrfs_apparaat}} {{pad/naar/doelmap}}`

- Herstel bestanden van een btrfs-bestandssysteem met een specifieke root-[t]ree `bytenr` (zie `btrfs-find-root`):

`sudo btrfs {{[rest|restore]}} -t {{bytenr}} {{pad/naar/btrfs_apparaat}} {{pad/naar/doelmap}}`

- Herstel bestanden van een btrfs-bestandssysteem (samen met metadata, uitgebreide attributen en symlinks) en overschrijf bestanden in het doel:

`sudo btrfs {{[rest|restore]}} {{[-m|--metadata]}} {{[-x|--xattr]}} {{[-S|--symlinks]}} {{[-o|--overwrite]}} {{pad/naar/btrfs_apparaat}} {{pad/naar/doelmap}}`
