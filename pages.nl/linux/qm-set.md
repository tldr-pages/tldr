# qm set

> Stel opties van een virtuele machine in.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_set>.

- Stel een naam in voor een VM in de GUI:

`qm {{[se|set]}} {{100}} --name {{vm_naam}}`

- Stel een VM in om automatisch te starten bij het opstarten:

`qm {{[se|set]}} {{100}} --autostart {{0|1}}`

- Stel het toegewezen aantal kernen van een VM in:

`qm {{[se|set]}} {{100}} --cores {{4}}`

- Stel de toegewezen hoeveelheid geheugen in:

`qm {{[se|set]}} {{100}} --memory {{8192}}`

- Geef een VM een netwerkapparaat en koppel dit via een bridge aan het hostnetwerk:

`qm {{[se|set]}} {{100}} --net{{0}} {{virtio|e1000|rtl8139|vmxnet3}},bridge=vmbr{{0}}`

- Verwijder een apparaat:

`qm {{[se|set]}} {{100}} --delete {{apparaatnaam0,apparaatnaam1,...}}`

- Geef een GPU-apparaat door aan de gast (passthrough):

`qm {{[se|set]}} {{100}} --hostpci{{0}} {{0000:00:02}},x-vga=1 --bios ovmf`
