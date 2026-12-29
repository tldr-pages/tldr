# pct set

> Stel containeropties in.
> Meer informatie: <https://pve.proxmox.com/pve-docs/pct.1.html#cli_pct_set>.

- Stel een container in om automatisch te starten bij het opstarten:

`pct {{[se|set]}} {{100}} --onboot`

- Geef een container een statisch IP-adres:

`pct {{[se|set]}} {{100}} --net0 name=eth0,bridge=vmbr0,ip={{10.0.0.100/24}},gw={{10.0.0.1}}`

- Stel het geheugen- en CPU-limiet van een container in:

`pct {{[se|set]}} {{100}} --memory {{8192}} --cpulimit {{4}}`

- Stel de hostnaam van een container in:

`pct {{[se|set]}} {{100}} --hostname {{nieuwe_naam}}`

- Mount een bestandslocatie van de host in een gast:

`pct {{[se|set]}} {{100}} --mp{{0}} /{{pad/naar/host_map}},mp=/{{pad/naar/gast_mountpunt}}`

- Stel containertags in:

`pct {{[se|set]}} {{100}} --tags {{tag1,tag2,...}}`

- Verwijder een optie:

`pct {{[se|set]}} {{100}} --delete {{unused0,net0,mp0,mp1,...}}`
