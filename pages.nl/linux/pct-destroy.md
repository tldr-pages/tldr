# pct destroy

> Vernietig een container.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_destroy>.

- Vernietig een container:

`pct {{[des|destroy]}} {{100}}`

- Vernietig een container, ook als deze draait:

`pct {{[des|destroy]}} {{100}} --force`

- Verwijder ook alle verwijzingen naar deze container:

`pct {{[des|destroy]}} {{100}} --purge`
