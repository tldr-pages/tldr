# qm showcmd

> Toon de commandoregel waarmee de VM wordt gestart (foutopsporingsinformatie).
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_showcmd>.

- Toon de commandoregel voor een specifieke virtuele machine:

`qm {{[sho|showcmd]}} {{100}}`

- Zet elke optie op een nieuwe regel om de leesbaarheid te verbeteren:

`qm {{[sho|showcmd]}} {{100}} --pretty {{true}}`

- Haal configuratiewaarden op uit een specifieke snapshot:

`qm {{[sho|showcmd]}} {{100}} --snapshot {{tekenreeks}}`
