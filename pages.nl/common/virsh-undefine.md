# virsh undefine

> Verwijder een virtuele machine.
> Meer informatie: <https://manned.org/virsh>.

- Verwijder alleen het configuratiebestand van de virtuele machine:

`virsh undefine --domain {{vm_naam}}`

- Verwijder het configuratiebestand en alle bijbehorende opslagvolumes:

`virsh undefine --domain {{vm_naam}} --remove-all-storage`

- Verwijder het configuratiebestand en de opgegeven opslagvolumes op basis van de doelnaam of bronnaam (zoals verkregen met het commando `virsh domblklist`):

`virsh undefine --domain {{vm_naam}} --storage {{sda,sdb,pad/naar/bron,...}}`
