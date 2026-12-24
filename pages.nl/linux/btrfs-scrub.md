# btrfs scrub

> Scrub btrfs-bestandssystemen om de data-integriteit te verifiëren.
> Het wordt aanbevolen om een scrub eenmaal per maand uit te voeren.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-scrub.html>.

- Start een scrub:

`sudo btrfs {{[sc|scrub]}} start {{pad/naar/btrfs_koppelpunt}}`

- Toon de status van een lopende of laatst voltooide scrub:

`sudo btrfs {{[sc|scrub]}} status {{pad/naar/btrfs_koppelpunt}}`

- Annuleer een lopende scrub:

`sudo btrfs {{[sc|scrub]}} {{[c|cancel]}} {{pad/naar/btrfs_koppelpunt}}`

- Hervat een eerder geannuleerde scrub:

`sudo btrfs {{[sc|scrub]}} {{[r|resume]}} {{pad/naar/btrfs_koppelpunt}}`

- Start een scrub, maar zet het programma niet op de achtergrond ([B]ackground):

`sudo btrfs {{[sc|scrub]}} start -B {{pad/naar/btrfs_koppelpunt}}`

- Start een scrub in stille modus (toont geen fouten of statistieken):

`sudo btrfs {{[sc|scrub]}} start {{[-q|--quiet]}} {{pad/naar/btrfs_koppelpunt}}`
