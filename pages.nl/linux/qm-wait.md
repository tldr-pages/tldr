# qm wait

> Wacht tot de virtuele machine gestopt is.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_wait>.

- Wacht tot de virtuele machine gestopt is:

`qm {{[w|wait]}} {{100}}`

- Wacht tot de virtuele machine gestopt is, met een time-out van 10 seconden:

`qm {{[w|wait]}} {{100}} --timeout 10`

- Stuur een verzoek tot afsluiten en wacht vervolgens tot de virtuele machine gestopt is, met een time-out van 10 seconden:

`qm {{[shu|shutdown]}} {{100}} && qm {{[w|wait]}} {{100}} --timeout 10`
