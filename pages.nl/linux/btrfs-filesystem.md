# btrfs filesystem

> Beheer btrfs-bestandssystemen.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-filesystem.html>.

- Toon het gebruik van het bestandssysteem (voer optioneel uit als root voor gedetailleerde informatie):

`btrfs {{[f|filesystem]}} {{[u|usage]}} {{pad/naar/btrfs_koppelpunt}}`

- Toon het gebruik per apparaat:

`sudo btrfs {{[f|filesystem]}} {{[sh|show]}} {{pad/naar/btrfs_koppelpunt}}`

- Defragmenteer een enkel bestand op een btrfs-bestandssysteem (vermijd dit terwijl een deduplicatie-agent draait):

`sudo btrfs {{[f|filesystem]}} {{[de|defragment]}} {{[-v|--verbose]}} {{pad/naar/bestand}}`

- Defragmenteer een map [r]ecursief (overschrijdt geen subvolumegrenzen):

`sudo btrfs {{[f|filesystem]}} {{[de|defragment]}} {{[-v|--verbose]}} -r {{pad/naar/map}}`

- Forceer het wegschrijven van nog niet geschreven datablokken naar schijf(ven):

`sudo btrfs {{[f|filesystem]}} {{[sy|sync]}} {{pad/naar/btrfs_koppelpunt}}`

- Vat het schijfgebruik van de bestanden in een map recursief samen:

`sudo btrfs {{[f|filesystem]}} du {{[-s|--summarize]}} {{pad/naar/map}}`

- Maak een swapbestand aan:

`sudo btrfs {{[f|filesystem]}} {{[m|mkswapfile]}} --size {{8g}} --uuid {{clear|random|time|uuid_value}} {{pad/naar/swapbestand}}`
