# btrfs check

> Controleer of repareer een btrfs-bestandssysteem.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-check.html>.

- Controleer een btrfs-bestandssysteem:

`sudo btrfs {{[c|check]}} {{pad/naar/partitie}}`

- Controleer en repareer een btrfs-bestandssysteem (gevaarlijk):

`sudo btrfs {{[c|check]}} --repair {{pad/naar/partitie}}`

- Toon de voortgang van de controle:

`sudo btrfs {{[c|check]}} {{[-p|--progress]}} {{pad/naar/partitie}}`

- Verifieer de checksum van elk datablok (als het bestandssysteem in orde is):

`sudo btrfs {{[c|check]}} --check-data-csum {{pad/naar/partitie}}`

- Gebruik het `n`-de superblok (`n` kan 0, 1 of 2 zijn):

`sudo btrfs {{[c|check]}} {{[-s|--super]}} {{n}} {{pad/naar/partitie}}`

- Herbouw de checksum-boom:

`sudo btrfs {{[c|check]}} --repair --init-csum-tree {{pad/naar/partitie}}`

- Herbouw de extent-boom:

`sudo btrfs {{[c|check]}} --repair --init-extent-tree {{pad/naar/partitie}}`
