# virt-convert

> Convert VMX or OVF virtual machines to native libvirt guests.
> Note: This command was removed in virt-manager 3.0.0, use `virt-v2v` instead.
> See also: `qemu-img`.
> More information: <https://manned.org/virt-convert>.

- Convert an OVA archive into a libvirt guest and start it:

`virt-convert {{path/to/vm.ova}}`

- Convert an extracted virtual machine containing `.vmx` and `.vmdk` files to qcow2 format:

`virt-convert {{path/to/directory}} {{[-D|--disk-format]}} qcow2`

- Copy disk images to a destination directory without converting their formats:

`virt-convert {{path/to/vm.vmx}} {{[-D|--disk-format]}} none --destination {{path/to/directory}}`

- Preview the generated libvirt XML without performing the conversion:

`virt-convert {{path/to/vm.vmx}} --print-xml`
