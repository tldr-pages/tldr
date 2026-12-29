# pct create

> Maak LXC-containers aan in Proxmox.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_create>.

- Maak een container aan op basis van een sjabloon met 4 GB grootte, 512 MiB geheugen en onbeperkte toegang tot de CPU:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:4`

- Geef een container een specifieke geheugenlimiet in megabytes:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:{{4}} --memory {{8192}}`

- Geef een container een hostnaam en een wachtwoord:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:{{4}} --hostname {{hostnaam}} --password {{wachtwoord}}`

- Geef een container netwerktoegang:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:{{4}} --net0 name={{eth0}},bridge={{vmbr0}},ip={{dhcp|manual|10.0.0.1/24}} --features nesting=1`

- Start een container direct na het aanmaken:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:{{4}} --start`

- Stel de container in om bij het opstarten van het systeem te starten:

`pct {{[cr|create]}} {{100}} {{local:vztmpl/distro-name.tar.zst}} --rootfs {{local-lvm}}:{{4}} --onboot`
