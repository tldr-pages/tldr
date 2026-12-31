# pct exec

> Voer een commando uit in een opgegeven container.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_exec>.

- Voer een commando uit in een container:

`pct {{[ex|exec]}} {{100}} {{commando}}`

- Open een Bash-shell in een container:

`pct {{[ex|exec]}} {{100}} bash`

- Geef argumenten mee aan het commando:

`pct {{[ex|exec]}} {{100}} -- {{commando}} {{argumenten}}`
