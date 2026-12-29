# virt-manager

> Een desktopgebruikersinterface voor het beheren van virtuele KVM- en Xen-machines en LXC-containers.
> Meer informatie: <https://manned.org/virt-manager>.

- Start de GUI:

`virt-manager`

- Maak verbinding met een hypervisor:

`virt-manager --connect {{hypervisor_uri}}`

- Fork het virt-manager-proces bij het opstarten niet naar de achtergrond:

`virt-manager --no-fork`

- Toon debuguitvoer:

`virt-manager --debug`

- Open de "Nieuwe VM"-wizard:

`virt-manager --show-domain-creator`

- Toon het domeindetailvenster voor een specifieke virtuele machine/container:

`virt-manager --show-domain-editor {{name|id|uuid}}`

- Toon het domeinprestatievenster voor een specifieke virtuele machine/container:

`virt-manager --show-domain-performance {{name|id|uuid}}`

- Toon het verbindingsdetailvenster:

`virt-manager --show-host-summary`
