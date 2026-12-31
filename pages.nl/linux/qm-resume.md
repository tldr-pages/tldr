# qm resume

> Hervat een virtuele machine.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_resume>.

- Hervat een specifieke virtuele machine:

`qm {{[resu|resume]}} {{100}}`

- Hervat een specifieke virtuele machine en negeer vergrendelingen (vereist root):

`sudo qm {{[resu|resume]}} {{100}} --skiplock true`
