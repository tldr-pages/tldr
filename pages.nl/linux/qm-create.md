# qm create

> Maak een virtuele machine aan of herstel er een in QEMU/KVM Virtual Machine Manager.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_create>.

- Maak een virtuele machine aan met toegang tot 512 MiB geheugen en 1 CPU-kern:

`qm {{[cr|create]}} {{100}}`

- Geef de virtuele machine een naam en start de machine automatisch na het aanmaken:

`qm {{[cr|create]}} {{100}} --name {{vm_naam}} --start`

- Geef een virtuele machine een opgegeven hoeveelheid geheugen en CPU's:

`qm {{[cr|create]}} {{100}} --memory {{8192}} --cores {{4}}`

- Geef het type besturingssysteem van de machine op:

`qm {{[cr|create]}} {{100}} --ostype {{win10}}`

- Vervang een bestaande machine (vereist archivering ervan):

`qm {{[cr|create]}} {{100}} --archive {{pad/naar/backupbestand.tar}} --force 1`

- Geef een script op dat automatisch wordt uitgevoerd afhankelijk van de status van de virtuele machine:

`qm {{[cr|create]}} {{100}} --hookscript {{pad/naar/script.pl}}`

- Geef het installatiemedium op:

`qm {{[cr|create]}} {{100}} --cdrom {{local:iso/install-media.iso}}`

- Maak een VM aan die zichzelf aan het hostnetwerk koppelt via een bridge:

`qm {{[cr|create]}} {{100}} --net{{0}} virtio,bridge=vmbr{{0}}`
