# virsh connect

> Maak verbinding met een hypervisor voor virtuele machines.
> Meer informatie: <https://manned.org/virsh>.

- Maak verbinding met de standaardhypervisor:

`virsh connect`

- Maak als root verbinding met de lokale QEMU/KVM-hypervisor:

`virsh connect qemu:///system`

- Start een nieuwe instantie van de hypervisor en maak er als lokale gebruiker verbinding mee:

`virsh connect qemu:///session`

- Maak als root verbinding met een externe hypervisor via SSH:

`virsh connect qemu+ssh://{{gebruikersnaam@hostnaam}}/system`
