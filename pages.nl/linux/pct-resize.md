# pct resize

> Wijzig de grootte van de opslag van een container.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_resize>.

- Wijzig de grootte van de container naar 20 GB:

`pct {{[resi|resize]}} {{100}} rootfs 20G`

- Voeg 10 GB toe aan de opslag van de container:

`pct {{[resi|resize]}} {{100}} rootfs +10G`

- Wijzig de grootte van een gemount volume:

`pct {{[resi|resize]}} {{100}} mp{{0}} {{+10G}}`
