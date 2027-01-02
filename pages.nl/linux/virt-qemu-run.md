# virt-qemu-run

> Experimenteel hulpprogramma om een QEMU-gast-VM onafhankelijk van `libvirtd` uit te voeren.
> Meer informatie: <https://libvirt.org/manpages/virt-qemu-run.html>.

- Voer een virtuele QEMU-machine uit:

`virt-qemu-run {{pad/naar/guest.xml}}`

- Voer een virtuele QEMU-machine uit en sla de status op in een specifieke map:

`virt-qemu-run {{[-r|--root]}} {{pad/naar/map}} {{pad/naar/guest.xml}}`

- Voer een virtuele QEMU-machine uit en toon uitgebreide informatie over het opstarten:

`virt-qemu-run {{[-v|--verbose]}} {{pad/naar/guest.xml}}`

- Toon de help:

`virt-qemu-run {{[-h|--help]}}`
