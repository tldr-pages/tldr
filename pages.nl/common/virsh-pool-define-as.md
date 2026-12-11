# virsh pool-define-as

> Maak vanuit de opgegeven argumenten een configuratiebestand in `/etc/libvirt/storage` voor een persistente opslagpool voor virtuele machines.
> Zie ook: `virsh pool-build`, `virsh pool-start`.
> Meer informatie: <https://manned.org/virsh>.

- Maak het configuratiebestand voor een opslagpool met de naam poolnaam met `/var/vms` als onderliggend opslagsysteem:

`virsh pool-define-as --name {{poolnaam}} --type {{dir}} --target {{/var/vms}}`
