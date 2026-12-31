# pct clone

> Kloon een container.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_clone>.

- Kloon een container:

`pct {{[cl|clone]}} {{100}} {{101}}`

- Kloon een container met een aangepaste naam:

`pct {{[cl|clone]}} {{100}} {{101}} --hostname {{hostnaam}}`

- Maak een volledige kloon in plaats van een gekoppelde kloon:

`pct {{[cl|clone]}} {{100}} {{101}} --full`
