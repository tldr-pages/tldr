# virt-clone

> Kloon een virtuele libvirt-machine.
> Meer informatie: <https://manned.org/virt-clone>.

- Kloon een virtuele machine en genereer automatisch een nieuwe naam, opslagpad en MAC-adres:

`virt-clone {{[-o|--original]}} {{vm_naam}} --auto-clone`

- Kloon een virtuele machine en geef de nieuwe naam, het opslagpad en het MAC-adres op:

`virt-clone {{[-o|--original]}} {{vm_naam}} {{[-n|--name]}} {{nieuwe_vm_naam}} {{[-f|--file]}} {{pad/naar/nieuwe_storage}} {{[-m|--mac]}} {{ff:ff:ff:ff:ff:ff|RANDOM}}`
