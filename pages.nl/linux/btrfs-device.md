# btrfs device

> Beheer apparaten in een btrfs-bestandssysteem.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-device.html>.

- Voeg een of meer apparaten toe aan een btrfs-bestandssysteem:

`sudo btrfs {{[d|device]}} {{[a|add]}} {{pad/naar/blokapparaat1 pad/naar/blokapparaat2 ...}} {{pad/naar/btrfs_bestandssysteem}}`

- Verwijder een apparaat uit een btrfs-bestandssysteem:

`sudo btrfs {{[d|device]}} {{[rem|remove]}} {{pad/naar/apparaat1|apparaat_id1 pad/naar/apparaat2|apparaat_id2 ...}}`

- Toon foutstatistieken:

`sudo btrfs {{[d|device]}} {{[st|stats]}} {{pad/naar/btrfs_bestandssysteem}}`

- Scan alle schijven en informeer de kernel over alle gedetecteerde btrfs-bestandssystemen:

`sudo btrfs {{[d|device]}} {{[sc|scan]}} {{[-d|--all-devices]}}`

- Toon gedetailleerde toewijzingsstatistieken per schijf:

`sudo btrfs {{[d|device]}} {{[u|usage]}} {{pad/naar/btrfs_bestandssysteem}}`
