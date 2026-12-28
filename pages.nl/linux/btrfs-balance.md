# btrfs balance

> Balanceer blokgroepen op een btrfs-bestandssysteem.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-balance.html>.

- Toon de status van een lopende of gepauzeerde balanceerbewerking:

`sudo btrfs {{[b|balance]}} status {{pad/naar/btrfs_bestandssysteem}}`

- Balanceer alle blokgroepen (traag; herschrijft alle blokken in het bestandssysteem):

`sudo btrfs {{[b|balance]}} start {{pad/naar/btrfs_bestandssysteem}}`

- Balanceer datablokgroepen die minder dan 15% gebruikt zijn en voer de bewerking op de achtergrond uit:

`sudo btrfs {{[b|balance]}} start {{[--bg|--background]}} -dusage=15 {{pad/naar/btrfs_bestandssysteem}}`

- Balanceer maximaal 10 metadata-chunks met minder dan 20% gebruik en minstens 1 chunk op een opgegeven apparaat `devid` (zie `btrfs filesystem show`):

`sudo btrfs {{[b|balance]}} start -musage=20,limit=10,devid=devid {{pad/naar/btrfs_bestandssysteem}}`

- Converteer datablokken naar raid6 en metadata naar raid1c3 (zie mkfs.btrfs(8) voor profielen):

`sudo btrfs {{[b|balance]}} start -dconvert=raid6 -mconvert=raid1c3 {{pad/naar/btrfs_bestandssysteem}}`

- Converteer datablokken naar raid1 en sla reeds geconverteerde chunks over (bijv. na een eerder geannuleerde conversie):

`sudo btrfs {{[b|balance]}} start -dconvert=raid1,soft {{pad/naar/btrfs_bestandssysteem}}`

- Annuleer, pauzeer of hervat een lopende of gepauzeerde balanceerbewerking:

`sudo btrfs {{[b|balance]}} {{cancel|pause|resume}} {{pad/naar/btrfs_bestandssysteem}}`
