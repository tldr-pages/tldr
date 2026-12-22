# btrfs

> Een bestandssysteem voor Linux gebaseerd op het copy-on-write-principe (COW).
> Sommige subcommando's, zoals `device`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs.html>.

- Maak een subvolume aan:

`sudo btrfs {{[su|subvolume]}} {{[c|create]}} {{pad/naar/subvolume}}`

- Toon subvolumes:

`sudo btrfs {{[su|subvolume]}} {{[l|list]}} {{pad/naar/koppelpunt}}`

- Toon informatie over het ruimtegebruik:

`sudo btrfs {{[f|filesystem]}} df {{pad/naar/koppelpunt}}`

- Schakel quota in:

`sudo btrfs {{[qu|quota]}} {{[e|enable]}} {{pad/naar/subvolume}}`

- Toon quota:

`sudo btrfs {{[qg|qgroup]}} {{[s|show]}} {{pad/naar/subvolume}}`
