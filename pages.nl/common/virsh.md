# virsh

> Beheer gastdomeinen van `virsh`.
> Opmerking: voor sommige van de onderstaande commando's moet `virsh --connect URI` expliciet worden opgegeven.
> Sommige subcommando's zoals `list` hebben hun eigen documentatie.
> Meer informatie: <https://libvirt.org/manpages/virsh.html>.

- Maak interactief verbinding met een hypervisorsessie:

`virsh {{[-c|--connect]}} {{qemu:///system|qemu:///session|xen:///system|lxc:///system|...}}`

- Toon alle domeinen:

`virsh {{[-c|--connect]}} {{uri}} list --all`

- Activeer een netwerk met de naam `default`:

`sudo virsh net-start {{default}}`

- Maak een domein aan vanuit een configuratiebestand:

`sudo virsh create {{pad/naar/configuratiebestand.xml}}`

- Bewerk het configuratiebestand van een domein (de editor kan worden gewijzigd met `$EDITOR` of `$VISUAL`):

`sudo virsh edit {{domein}}`

- Start/herstart/reset/sluit af/vernietig/onderbreek/hervat een domein:

`sudo virsh {{start|reboot|reset|shutdown|destroy|suspend|resume}} {{domein}}`

- Sla de huidige actieve toestand van een domein (RAM, maar niet de schijfstatus) op in een statusbestand (het domein wordt uitgeschakeld):

`sudo virsh save {{domein}} {{pad/naar/statusbestand}}`

- Verwijder de opslag en snapshots van een gestopt domein:

`sudo virsh undefine {{domein}} --remove-all-storage --snapshots-metadata`
