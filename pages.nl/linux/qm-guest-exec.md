# qm guest exec

> Voer een specifiek commando uit via een gastagent.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_guest_exec>.

- Voer een specifiek commando uit via een gastagent:

`qm {{[g|guest]}} exec {{100}} {{commando}} {{argument1 argument2 ...}}`

- Voer een specifiek commando asynchroon uit via een gastagent:

`qm {{[g|guest]}} exec {{100}} {{argument1 argument2 ...}} --synchronous 0`

- Voer een specifiek commando uit via een gastagent met een opgegeven time-out van 10 seconden:

`qm {{[g|guest]}} exec {{100}} {{argument1 argument2...}} --timeout 10`

- Voer een specifiek commando uit via een gastagent en stuur invoer van `stdin` tot EOF door naar de gastagent:

`qm {{[g|guest]}} exec {{100}} {{argument1 argument2 ...}} --pass-stdin 1`
