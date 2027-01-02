# pct

> Beheer LXC-containers in Proxmox.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html>.

- Toon alle containers:

`pct list`

- Start/stop/herstart een specifieke container:

`pct {{start|stop|reboot}} {{100}}`

- Open de shell van een specifieke container:

`pct {{[en|enter]}} {{100}}`

- Maak een container aan op basis van een sjabloon met 4 GB grootte:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:4`

- Wijzig de schijfgrootte van de container naar 20 GB:

`pct {{[resi|resize]}} {{100}} {{rootfs|mpX}} {{20G}}`

- Toon de configuratie van een container, met vermelding van de ID:

`pct {{[conf|config]}} {{100}}`

- Maak een snapshot van een specifieke container met een beschrijving:

`pct {{[sn|snapshot]}} {{100}} {{mijn-snapshot}} --description {{Mijn snapshotbeschrijving}}`

- Vernietig een container en verwijder alle gerelateerde bronnen:

`pct {{[des|destroy]}} {{100}} --purge`
